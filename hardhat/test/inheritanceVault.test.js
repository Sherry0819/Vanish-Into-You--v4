import { expect } from "chai";
import { ethers } from "hardhat";

describe("InheritanceVault (v4 demo)", function () {
  it("runs bonded claim -> execute distribution", async function () {
    const [owner, b1, b2, exec] = await ethers.getSigners();

    const LegacyRegistry = await ethers.getContractFactory("LegacyRegistry");
    const reg = await LegacyRegistry.deploy();
    await reg.waitForDeployment();

    const InheritanceVault = await ethers.getContractFactory("InheritanceVault");
    const vault = await InheritanceVault.deploy(owner.address, await reg.getAddress());
    await vault.waitForDeployment();

    await vault.setBeneficiaries([b1.address, b2.address], [5000, 5000]);
    await owner.sendTransaction({ to: await vault.getAddress(), value: ethers.parseEther("1") });

    // tiny params
    await vault.setParams(1, 1, ethers.parseEther("0.01"), 5000, 500);

    // wait inactivity
    await new Promise((r) => setTimeout(r, 1200));
    await vault.connect(b1).initiateClaim({ value: ethers.parseEther("0.01") });

    await new Promise((r) => setTimeout(r, 1200));
    await expect(vault.connect(exec).executeDistribution()).to.not.be.reverted;
  });
});
