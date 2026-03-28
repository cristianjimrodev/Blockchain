import { buildModule } from "@nomicfoundation/hardhat-ignition/modules";

export default buildModule("MiTokenModule", (m) => {
  // Crear 1,000,000 de tokens al desplegar
  const token = m.contract("MiToken", [1_000_000n]);

  return { token };
});
