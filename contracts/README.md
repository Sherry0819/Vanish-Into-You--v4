# Contracts

Reference Solidity contracts for **Vanish Into You**.

## Included

- `interfaces/ILegacyRegistry.sol` — registers bundles and emits release events
- `legacy/LegacyRegistry.sol` — demo registry implementation (owner-triggered release)

- `interfaces/IInheritanceVault.sol` — interface for inheritance vaults
- `legacy/InheritanceVault.sol` — runnable **ETH-only** vault:
  - owner `checkIn()`
  - beneficiary `initiateClaim()` with **bond**
  - owner `cancelClaim()` within **challenge window**
  - permissionless `executeDistribution()` after window + executor reward

## Notes
- ERC20/NFT transfers, attestation logic, and registry authorization are roadmap items.
- Keys are never stored on-chain; only pointers/events are emitted.
