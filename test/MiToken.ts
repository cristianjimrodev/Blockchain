import { expect } from "chai";
import { network } from "hardhat";

const { ethers } = await network.connect();

describe("MiToken", function () {
  it("Debe asignar el supply inicial al creador", async function () {
    const [owner] = await ethers.getSigners();
    const token = await ethers.deployContract("MiToken", [1000n]);

    expect(await token.totalSupply()).to.equal(1000n);
    expect(await token.balanceOf(owner.address)).to.equal(1000n);
  });

  it("Debe transferir tokens entre cuentas", async function () {
    const [owner, alice, bob] = await ethers.getSigners();
    const token = await ethers.deployContract("MiToken", [1000n]);

    // Owner envía 100 tokens a Alice
    await token.transfer(alice.address, 100n);
    expect(await token.balanceOf(alice.address)).to.equal(100n);
    expect(await token.balanceOf(owner.address)).to.equal(900n);

    // Alice envía 50 tokens a Bob
    await token.connect(alice).transfer(bob.address, 50n);
    expect(await token.balanceOf(alice.address)).to.equal(50n);
    expect(await token.balanceOf(bob.address)).to.equal(50n);
  });

  it("Debe fallar si no tienes suficiente saldo", async function () {
    const [owner, alice] = await ethers.getSigners();
    const token = await ethers.deployContract("MiToken", [1000n]);

    // Alice intenta enviar tokens sin tener saldo
    await expect(
      token.connect(alice).transfer(owner.address, 1n)
    ).to.be.revertedWith("Saldo insuficiente");
  });

  it("Debe permitir al owner crear nuevos tokens", async function () {
    const [owner, alice] = await ethers.getSigners();
    const token = await ethers.deployContract("MiToken", [1000n]);

    await token.mint(alice.address, 500n);
    expect(await token.balanceOf(alice.address)).to.equal(500n);
    expect(await token.totalSupply()).to.equal(1500n);
  });

  it("No debe permitir a otros crear tokens", async function () {
    const [owner, alice] = await ethers.getSigners();
    const token = await ethers.deployContract("MiToken", [1000n]);

    await expect(
      token.connect(alice).mint(alice.address, 999n)
    ).to.be.revertedWith("Solo el owner puede crear tokens");
  });

  it("Debe emitir evento Transfer al transferir", async function () {
    const [owner, alice] = await ethers.getSigners();
    const token = await ethers.deployContract("MiToken", [1000n]);

    await expect(token.transfer(alice.address, 100n))
      .to.emit(token, "Transfer")
      .withArgs(owner.address, alice.address, 100n);
  });
});
