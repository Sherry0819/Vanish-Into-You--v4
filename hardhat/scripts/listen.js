import fs from "fs";
import path from "path";
import { ethers } from "ethers";

const RPC_URL = process.env.RPC_URL || "http://127.0.0.1:8545";

function readJSON(rel) {
  const p = path.join(process.cwd(), rel);
  return JSON.parse(fs.readFileSync(p, "utf-8"));
}

async function main() {
  const provider = new ethers.JsonRpcProvider(RPC_URL);

  const addrs = readJSON("artifacts_local/addresses.json");
  const vaultAddr = addrs.inheritanceVault;

  // Minimal ABI for events
  const abi = [
    "event CheckedIn(address indexed owner, uint256 timestamp)",
    "event ClaimInitiated(address indexed owner, address indexed claimant, uint256 bond, uint256 timestamp)",
    "event ClaimCanceled(address indexed owner, address indexed by, uint256 slashed, uint256 refunded, uint256 timestamp)",
    "event DistributionExecuted(address indexed owner, address indexed executor, uint256 executorReward, uint256 timestamp)"
  ];

  const vault = new ethers.Contract(vaultAddr, abi, provider);

  console.log("Listening on", RPC_URL);
  console.log("InheritanceVault:", vaultAddr);

  vault.on("CheckedIn", (owner, ts) => {
    console.log("[CheckedIn]", { owner, ts: ts.toString() });
  });

  vault.on("ClaimInitiated", (owner, claimant, bond, ts) => {
    console.log("[ClaimInitiated]", { owner, claimant, bond: bond.toString(), ts: ts.toString() });
  });

  vault.on("ClaimCanceled", (owner, by, slashed, refunded, ts) => {
    console.log("[ClaimCanceled]", {
      owner,
      by,
      slashed: slashed.toString(),
      refunded: refunded.toString(),
      ts: ts.toString()
    });
  });

  vault.on("DistributionExecuted", (owner, executor, reward, ts) => {
    console.log("[DistributionExecuted]", { owner, executor, reward: reward.toString(), ts: ts.toString() });
  });

  console.log("Press Ctrl+C to stop.");
}

main().catch((e) => {
  console.error(e);
  process.exit(1);
});
