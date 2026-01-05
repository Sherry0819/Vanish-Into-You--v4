# Vanish Into You

**Vanish Into You** is a decentralized digital legacy protocol that manages:

1) **On-chain inheritance** via smart contracts  
2) **Off-chain private legacy bundles** via encryption + controlled release  
3) **Digital Profile** (AI-assisted memorial & style) derived from authorized text traces

> Philosophy: **on-chain decides *when/who***, off-chain decides **what/how**.

---

## What’s implemented in this repo (v3)

### Digital Profile (fully runnable, offline)
- Builds an interpretable persona profile (Style DNA + topics)
- Generates a memorial portrait (`reports/portrait.md`)
- Style-conditioned writer (rule-based; no LLM required)

### Solidity (runnable ETH-only inheritance vault)
- `contracts/legacy/InheritanceVault.sol` implements:
  - owner `checkIn()`
  - beneficiary `initiateClaim()` with **bond**
  - owner `cancelClaim()` within **challenge window**
  - permissionless `executeDistribution()` after window + executor reward

---

## Quickstart (offline demo)

```bash
python -m venv .venv
source .venv/bin/activate      # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python run_all.py
```

---

## Disclaimer
Prototype for research / demonstration. Not legal/medical/financial advice.


## Local blockchain demo (Hardhat v4)

A full local deploy + execution + event listening demo is included in `hardhat/`.

```bash
cd hardhat
npm install
npm run node     # terminal A
npm run deploy   # terminal B
npm run listen   # terminal C
npm run demo     # terminal D
```
