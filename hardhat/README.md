# Hardhat (v4) — Local Deploy + Demo + Event Listener

This folder turns **Vanish Into You** into a runnable local blockchain demo using **Hardhat**.

## Prereqs
- Node.js (LTS recommended)
- npm

## Install
```bash
cd hardhat
npm install
```

## Terminal A — start local chain
```bash
npm run node
```

## Terminal B — deploy contracts
```bash
npm run deploy
```

This writes `hardhat/artifacts_local/addresses.json`.

## Terminal C — listen for events
```bash
npm run listen
```

## Terminal D — run the end-to-end demo (bonded claim → execute)
```bash
npm run demo
```

You should see events printed in the listener terminal.

## Notes
- The demo shortens `inactivityTimeout` and `challengePeriod` to seconds so you can see the flow quickly.
- This is **ETH-only** for v4. ERC20/NFT support is a roadmap item.
