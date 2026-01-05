# Threat Model

Focus: inheritance triggers + off-chain bundle release.

## Assets at risk
- On-chain funds held by the vault (ETH in v3 demo)
- Confidentiality of off-chain legacy bundles
- Premature release / theft via false claims

## Adversaries
1) Malicious beneficiary attempts premature claim
2) External spammer attempts repeated claims (DoS)
3) Guardian/attester compromise (roadmap)
4) Key leakage (off-chain)

## Implemented mitigations (v3)

### A) Premature beneficiary claim
- **Inactivity gate**: claims only after `block.timestamp > lastActive + inactivityTimeout`
- **Challenge window**: owner can cancel during `challengePeriod` (proof-of-life)
- **Bond + slashing**: claimant posts `bondAmount`; if owner cancels, a fraction `slashBps` is slashed to treasury

### B) Spam / DoS
- **Access control**: only configured beneficiaries can initiate claims
- **Upfront cost**: bond makes repeated claims expensive
- (Roadmap) per-beneficiary cooldown

### C) Liveness (nobody executes)
- **Permissionless execution**: anyone can execute after challenge window
- **Executor reward**: a share of bond incentivizes execution

### D) Off-chain confidentiality
- Bundles encrypted off-chain; chain stores only hashes/pointers/events
- Release is modeled as an event (`LegacyBundleReleased`) consumed by unlockers

## Roadmap
- Threshold attestations (t-of-m) for official documents
- Guardian quorum accelerators
- Slashing to challengers instead of treasury
- ERC20/NFT support with safe transfer libraries
