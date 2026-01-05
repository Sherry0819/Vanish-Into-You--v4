// SPDX-License-Identifier: MIT
pragma solidity ^0.8.20;

interface IInheritanceVault {
    event CheckedIn(address indexed owner, uint256 timestamp);

    event ClaimInitiated(address indexed owner, address indexed claimant, uint256 bond, uint256 timestamp);
    event ClaimCanceled(address indexed owner, address indexed by, uint256 slashed, uint256 refunded, uint256 timestamp);
    event DistributionExecuted(address indexed owner, address indexed executor, uint256 executorReward, uint256 timestamp);

    event BeneficiariesSet(address indexed owner, address[] beneficiaries, uint256[] bps);
    event ParamsSet(address indexed owner, uint64 inactivityTimeout, uint64 challengePeriod, uint256 bondAmount, uint16 slashBps, uint16 executorRewardBps);

    function owner() external view returns (address);

    function checkIn() external;

    function initiateClaim() external payable;
    function cancelClaim() external;
    function executeDistribution() external;

    function setBeneficiaries(address[] calldata beneficiaries, uint256[] calldata bps) external;
    function setParams(uint64 inactivityTimeout, uint64 challengePeriod, uint256 bondAmount, uint16 slashBps, uint16 executorRewardBps) external;
}
