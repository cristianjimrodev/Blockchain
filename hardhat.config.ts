import hardhatToolboxMochaEthersPlugin from "@nomicfoundation/hardhat-toolbox-mocha-ethers";
import { defineConfig } from "hardhat/config";

export default defineConfig({
  plugins: [hardhatToolboxMochaEthersPlugin],
  solidity: {
    profiles: {
      default: {
        version: "0.8.28",
      },
      production: {
        version: "0.8.28",
        settings: {
          optimizer: {
            enabled: true,
            runs: 200,
          },
        },
      },
    },
  },
  networks: {
    // Red simulada en memoria — para tests rápidos
    hardhatLocal: {
      type: "edr-simulated",
      chainType: "l1",
    },
    // Red local persistente — conecta al nodo corriendo en puerto 8545
    localhost: {
      type: "http",
      url: "http://127.0.0.1:8545",
    },
  },
});
