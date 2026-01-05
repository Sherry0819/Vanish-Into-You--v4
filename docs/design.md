# Vanish Into You — System Design

## Goal
Define how **on-chain assets** and **off-chain private information** are transferred after death or permanent inactivity,
and optionally produce a **Digital Profile** for memorialization.

## Architecture
- **On-chain:** `InheritanceVault.sol` (ETH demo) + registries + events
- **Off-chain:** encryption utilities + Digital Profile generation
- **Bridge:** on-chain events (e.g., `LegacyBundleReleased`) are consumed by off-chain unlockers

## Inheritance flow (v3 demo)
1) Owner deposits ETH to the vault and sets beneficiaries (bps sum to 100%).
2) Owner periodically calls `checkIn()`.
3) After inactivity timeout, a beneficiary initiates a **bonded claim**.
4) Owner can cancel within challenge window (proof-of-life).
5) After challenge window, anyone can execute distribution (permissionless execution + executor reward).
