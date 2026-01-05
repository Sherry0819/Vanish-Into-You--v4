import fs from "fs";
import path from "path";
import { ethers } from "hardhat";

function writeJSON(rel, obj) {
  const outPath = path.join(process.cwd(), rel);
  fs.mkdirSync(path.dirname(outPath), { recursive: true });
  fs.writeFileSync(outPath, JSON.stringify(obj, null, 2));
}

async function main() {
  const [deployer] = await ethers.getSigners();
  console.log("Deployer:", deployer.address);

  // Deploy LegacyRegistry (demo)
  const LegacyRegistry = await ethers.getContractFactory("LegacyRegistry");
  const legacyRegistry = await LegacyRegistry.deploy();
  await legacyRegistry.waitForDeployment();
  const legacyRegistryAddr = await legacyRegistry.getAddress();
  console.log("LegacyRegistry:", legacyRegistryAddr);

  // Deploy InheritanceVault (ETH-only demo)
  const treasury = deployer.address; // demo: treasury = deployer
  const InheritanceVault = await ethers.getContractFactory("InheritanceVault");
  const vault = await InheritanceVault.deploy(treasury, legacyRegistryAddr);
  await vault.waitForDeployment();
  const vaultAddr = await vault.getAddress();
  console.log("InheritanceVault:", vaultAddr);

  // Persist addresses for other scripts (listener/demo)
  writeJSON("artifacts_local/addresses.json", {
    chain: "localhost",
    legacyRegistry: legacyRegistryAddr,
    inheritanceVault: vaultAddr
  });

  console.log("Saved: artifacts_local/addresses.json");
}

main().catch((e) => {
  console.error(e);
  process.exitCode = 1;
});
