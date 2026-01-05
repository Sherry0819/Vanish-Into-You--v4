// SPDX-License-Identifier: MIT
pragma solidity ^0.8.20;

interface ILegacyRegistry {
    event LegacyBundleRegistered(address indexed owner, bytes32 indexed bundleHash, string bundleURI);
    event LegacyBundleReleased(address indexed owner, address indexed beneficiary, bytes32 indexed bundleHash, string keyPointer);

    function registerBundle(bytes32 bundleHash, string calldata bundleURI) external;
    function releaseBundle(address beneficiary, bytes32 bundleHash, string calldata keyPointer) external;
}
