# Onchain Addresses

Canonical TEC smart-contract addresses, reconstructed from the archived repositories
(`tec-abc-subgraph`, `tec-abc-dashboard`, `tec-shutdown`, `TECredeem`) and cross-checked
against public block explorers and the TEC forum. The TEC token on Gnosis is confirmed on
GnosisScan. Verify independently before relying on any single address.

## Gnosis Chain (xDai) — operating era, 2022–2023

| Contract | Address |
| --- | --- |
| TEC token (`TEC`) | 0x5dF8339c5E282ee48c0c7cE8A7d01a73D38B3B27 |
| Augmented Bonding Curve | 0x74ade20c12067e2f9457c037809a73f35694f99f |
| Bonding Curve Reserve | 0x4a3C145c35Fa0daa58Cb5BD93CE905B086087246 |
| Common Pool (ABC funding pool) | 0x01d9c9Ca040e90fEB47c7513d9A3574f6e1317bD |
| Token Manager | 0x080C696B7bD6d830BF5092Fe7DFcb72B42BdD8b7 |
| Bancor Formula | 0xA4e28453b4F3fcB251EEbe1aC2798eEE55e2bE6a |
| Collateral token (wxDai) | 0xe91D153E0b41518A2Ce8Dd3D7944Fa863463a97d |
| TEC Gardens DAO (Conviction Voting) | 0x1fc7e8d8e4bbbef77a4d035aec189373b52125a8 |

## Optimism (OP Mainnet) — post-migration & sunset, 2023–2026

| Contract | Address |
| --- | --- |
| TEC token (Optimism) | 0x8fc7c1109c08904160d6ae36482b79814d45eb78 |
| Redemption / claim contract (operative — carries claim activity) | 0x55456B5a78b1EA17771caf0f99C7fEd7292670A5 |
| TEC Claim (shutdown-repo deployment — unused, no on-chain activity) | 0x873f0EFeA1a72B2a5ff6ef755fF5Cbf80A324D43 |
| TEC Claim Factory | 0xFEBBaABB9Afce6a61828893E52acf8BEF4b7D8e3 |
| TEC Claim Implementation | 0x4C32c8517C1D61ff395F4E5d7aFf985fa49E0Ce6 |
| Controlling owner (Safe) | 0x7eead728a790bb1801137349f7cc1e9dcd163b71 |
| Redemption asset — DAI | 0xDA10009cBd5D07dd0CeCc66161FC93D7c9000da1 |
| Redemption asset — rETH | 0x9Bcef72be871e61ED4fBbc7630889beE758eb81D |

## Redemption

- Distribution: two-token (rETH + DAI) to `$TEC` holders at sunset.
- On-chain `claimDeadline`: 1781924400 = 2026-06-20 03:00 UTC (redemption window closed ~19 June 2026).

## Sources / provenance

- Repos: tec-abc-subgraph (subgraph.yaml), tec-abc-dashboard (config.json), tec-shutdown (ignition/parameters/optimism.json, deployments/chain-10), TECredeem (src/lib/contracts.ts).
- GnosisScan token page for 0x5dF8…3B27 (TEC token, Gnosis).
- TEC forum: "$TEC Token Infrastructure & Utility Report" and "TEC redemption claims status update".
