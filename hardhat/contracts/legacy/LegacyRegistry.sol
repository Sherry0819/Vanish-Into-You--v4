// SPDX-License-Identifier: MIT
pragma solidity ^0.8.20;

import "../interfaces/ILegacyRegistry.sol";

/**
 * @notice Reference implementation for demonstration.
 * In production: restrict who can call releaseBundle (vault / guardians / attesters), add revocation, etc.
 */
contract LegacyRegistry is ILegacyRegistry {
    struct Bundle {
        address owner;
        string uri;
        bool exists;
    }

    mapping(bytes32 => Bundle) public bundles;

    function registerBundle(bytes32 bundleHash, string calldata bundleURI) external {
        require(!bundles[bundleHash].exists, "already registered");
        bundles[bundleHash] = Bundle({owner: msg.sender, uri: bundleURI, exists: true});
        emit LegacyBundleRegistered(msg.sender, bundleHash, bundleURI);
    }

    function releaseBundle(address beneficiary, bytes32 bundleHash, string calldata keyPointer) external {
        require(bundles[bundleHash].exists, "unknown bundle");
        // Demo: allow owner to release. In real system, this is triggered by inheritance policy.
        require(msg.sender == bundles[bundleHash].owner, "only owner (demo)");
        emit LegacyBundleReleased(bundles[bundleHash].owner, beneficiary, bundleHash, keyPointer);
    }
}
