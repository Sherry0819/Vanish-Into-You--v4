import fs from "fs";
import path from "path";
import { ethers } from "hardhat";

function readJSON(rel) {
  const p = path.join(process.cwd(), rel);
  return JSON.parse(fs.readFileSync(p, "utf-8"));
}

async function main() {
  const addrs = readJSON("artifacts_local/addresses.json");
  const vaultAddr = addrs.inheritanceVault;

  const [owner, bene1, bene2, executor] = await ethers.getSigners();

  const vault = await ethers.getContractAt("InheritanceVault", vaultAddr);

  // 1) set beneficiaries 50/50
  const beneficiaries = [bene1.address, bene2.address];
  const bps = [5000, 5000];

  console.log("Setting beneficiaries...");
  const tx1 = await vault.connect(owner).setBeneficiaries(beneficiaries, bps);
  await tx1.wait();

  // 2) deposit ETH into vault
  console.log("Depositing 1 ETH into vault...");
  await owner.sendTransaction({ to: vaultAddr, value: ethers.parseEther("1.0") });

  // 3) for demo, reduce inactivityTimeout + challengePeriod
  console.log("Setting short params for demo...");
  const inactivityTimeout = 5;  // seconds
  const challengePeriod = 5;    // seconds
  const bondAmount = ethers.parseEther("0.01");
  const slashBps = 5000;
  const executorRewardBps = 500;
  const tx2 = await vault.connect(owner).setParams(inactivityTimeout, challengePeriod, bondAmount, slashBps, executorRewardBps);
  await tx2.wait();

  console.log("Waiting for inactivity timeout...");
  await new Promise((r) => setTimeout(r, 6000));

  // 4) beneficiary initiates claim with bond
  console.log("Beneficiary initiates claim...");
  const tx3 = await vault.connect(bene1).initiateClaim({ value: bondAmount });
  await tx3.wait();

  console.log("Waiting for challenge period to pass...");
  await new Promise((r) => setTimeout(r, 6000));

  // 5) permissionless execution by executor
  console.log("Executor executes distribution...");
  const tx4 = await vault.connect(executor).executeDistribution();
  const rc = await tx4.wait();
  console.log("Executed. Gas used:", rc.gasUsed.toString());

  console.log("Demo complete.");
}

main().catch((e) => {
  console.error(e);
  process.exitCode = 1;
});
