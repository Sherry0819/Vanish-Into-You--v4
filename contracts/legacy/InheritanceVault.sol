// SPDX-License-Identifier: MIT
pragma solidity ^0.8.20;

import "../interfaces/IInheritanceVault.sol";
import "../interfaces/ILegacyRegistry.sol";

/**
 * @title InheritanceVault
 * @notice Demonstration-grade inheritance vault for Vanish Into You.
 *
 * - Owner periodically calls checkIn() to refresh liveness.
 * - After inactivity timeout, a beneficiary can initiate a bonded claim.
 * - During challenge period, owner can cancel (proof-of-life).
 * - After challenge period, anyone can execute distribution (permissionless execution) to ensure liveness.
 *
 * v3 demo: ETH-only distribution. ERC20/NFT extensions are a roadmap item.
 */
contract InheritanceVault is IInheritanceVault {
    address public override owner;

    modifier onlyOwner() {
        require(msg.sender == owner, "only owner");
        _;
    }

    uint64 public inactivityTimeout = 180 days;
    uint64 public challengePeriod = 14 days;
    uint256 public bondAmount = 0.01 ether;
    uint16 public slashBps = 5000;         // 50%
    uint16 public executorRewardBps = 500; // 5%

    uint256 public lastActive;

    address[] public beneficiaries;
    uint256[] public beneficiaryBps; // must sum to 10_000
    mapping(address => bool) public isBeneficiary;

    bool public claimActive;
    address public claimInitiator;
    uint256 public claimBond;
    uint256 public claimStart;

    address public treasury;

    // Optional: bundle release signal (event only in v3 demo)
    ILegacyRegistry public legacyRegistry;
    bytes32 public legacyBundleHash;
    string public legacyKeyPointer;

    constructor(address _treasury, address _legacyRegistry) {
        owner = msg.sender;
        treasury = _treasury == address(0) ? msg.sender : _treasury;
        legacyRegistry = ILegacyRegistry(_legacyRegistry);
        lastActive = block.timestamp;
        emit CheckedIn(owner, lastActive);
    }

    receive() external payable {}

    function setParams(
        uint64 _inactivityTimeout,
        uint64 _challengePeriod,
        uint256 _bondAmount,
        uint16 _slashBps,
        uint16 _executorRewardBps
    ) external onlyOwner {
        require(_inactivityTimeout >= 7 days, "timeout too small");
        require(_challengePeriod >= 1 days, "challenge too small");
        require(_slashBps <= 10_000, "slash bps");
        require(_executorRewardBps <= 2_000, "reward too big"); // cap 20%

        inactivityTimeout = _inactivityTimeout;
        challengePeriod = _challengePeriod;
        bondAmount = _bondAmount;
        slashBps = _slashBps;
        executorRewardBps = _executorRewardBps;

        emit ParamsSet(owner, inactivityTimeout, challengePeriod, bondAmount, slashBps, executorRewardBps);
    }

    function setBeneficiaries(address[] calldata _beneficiaries, uint256[] calldata _bps) external onlyOwner {
        require(_beneficiaries.length > 0, "no beneficiaries");
        require(_beneficiaries.length == _bps.length, "len mismatch");

        // clear old
        for (uint256 i = 0; i < beneficiaries.length; i++) {
            isBeneficiary[beneficiaries[i]] = false;
        }

        uint256 sum = 0;
        for (uint256 i = 0; i < _beneficiaries.length; i++) {
            require(_beneficiaries[i] != address(0), "zero beneficiary");
            require(_bps[i] > 0, "zero bps");
            isBeneficiary[_beneficiaries[i]] = true;
            sum += _bps[i];
        }
        require(sum == 10_000, "bps must sum 100%");

        beneficiaries = _beneficiaries;
        beneficiaryBps = _bps;

        emit BeneficiariesSet(owner, _beneficiaries, _bps);
    }

    function setLegacyBundle(bytes32 bundleHash, string calldata keyPointer) external onlyOwner {
        legacyBundleHash = bundleHash;
        legacyKeyPointer = keyPointer;
    }

    function checkIn() external override onlyOwner {
        lastActive = block.timestamp;
        emit CheckedIn(owner, lastActive);
    }

    function initiateClaim() external payable override {
        require(isBeneficiary[msg.sender], "only beneficiary");
        require(!claimActive, "claim active");
        require(block.timestamp > lastActive + inactivityTimeout, "owner still active");
        require(msg.value >= bondAmount, "bond required");

        claimActive = true;
        claimInitiator = msg.sender;
        claimBond = msg.value;
        claimStart = block.timestamp;

        emit ClaimInitiated(owner, msg.sender, msg.value, claimStart);
    }

    function cancelClaim() external override onlyOwner {
        require(claimActive, "no claim");
        claimActive = false;

        uint256 slashed = (claimBond * slashBps) / 10_000;
        uint256 refunded = claimBond - slashed;

        if (slashed > 0) {
            (bool s1, ) = payable(treasury).call{value: slashed}("");
            require(s1, "slash transfer failed");
        }
        if (refunded > 0) {
            (bool s2, ) = payable(claimInitiator).call{value: refunded}("");
            require(s2, "refund failed");
        }

        lastActive = block.timestamp;
        emit ClaimCanceled(owner, msg.sender, slashed, refunded, block.timestamp);
        emit CheckedIn(owner, lastActive);

        claimInitiator = address(0);
        claimBond = 0;
        claimStart = 0;
    }

    function executeDistribution() external override {
        require(claimActive, "no claim");
        require(block.timestamp >= claimStart + challengePeriod, "still in challenge");
        claimActive = false;

        // Pay executor reward from bond
        uint256 reward = (claimBond * executorRewardBps) / 10_000;
        uint256 remainingBond = claimBond - reward;

        if (reward > 0) {
            (bool r, ) = payable(msg.sender).call{value: reward}("");
            require(r, "reward failed");
        }
        if (remainingBond > 0) {
            (bool t, ) = payable(treasury).call{value: remainingBond}("");
            require(t, "bond to treasury failed");
        }

        uint256 bal = address(this).balance;
        require(bal > 0, "no assets");
        require(beneficiaries.length > 0 && beneficiaries.length == beneficiaryBps.length, "beneficiaries unset");

        for (uint256 i = 0; i < beneficiaries.length; i++) {
            uint256 amt = (bal * beneficiaryBps[i]) / 10_000;
            if (amt > 0) {
                (bool ok, ) = payable(beneficiaries[i]).call{value: amt}("");
                require(ok, "payout failed");
            }
        }

        // Emit a bundle release event for off-chain unlockers (demo).
        if (legacyBundleHash != bytes32(0)) {
            emit ILegacyRegistry.LegacyBundleReleased(owner, beneficiaries[0], legacyBundleHash, legacyKeyPointer);
        }

        emit DistributionExecuted(owner, msg.sender, reward, block.timestamp);

        claimInitiator = address(0);
        claimBond = 0;
        claimStart = 0;
    }

    function getBeneficiaries() external view returns (address[] memory, uint256[] memory) {
        return (beneficiaries, beneficiaryBps);
    }
}
