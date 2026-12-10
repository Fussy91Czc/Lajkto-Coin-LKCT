# LKCT v1.2 production node · protocol v17 and post-quantum transactions

The official LKCT mainnet node runs `0.18.5.1-d01a6266b`. Consensus v17, staking and the public-amount post-quantum migration and spending rules are scheduled from block **100,000**. Mainnet retains its existing genesis, chain data and wallet balances. Post-quantum protection applies to confirmed protected outputs after wallet migration.

## Downloads

| Linux x86_64 host | Signed package | SHA-256 |
| --- | --- | --- |
| Ubuntu 24.04 | [Operator ZIP](https://lajkto.eu/lkct/downloads/LKCT-Node-PQ-100000-Linux-x86_64-signed.zip) | `bc370a8dbc256ec0c5030ef0128a9c540d644918bdb79c16e818196a3882a3d5` |
| Ubuntu 22.04 and Debian 11 | [Portable operator ZIP](https://lajkto.eu/lkct/downloads/LKCT-Node-PQ-100000-Linux-Ubuntu22.04-Debian11-x86_64-signed.zip) | `8ae1a4060bf0078e381fd74660b805b11a718df1e157d5fc571d6a2fc6c7da3a` |

[Signed operator binaries on GitHub](https://github.com/Fussy91Czc/Lajkto-Coin-LKCT/releases/tag/v1.2-operator-pq-100000) · [Verification and pool instructions](../pool-r2/README.md#1-install-the-signed-v17-node) · [Network status](https://lajkto.eu/postquantum/)

The Ubuntu 24.04 daemon matches the official production executable, SHA-256 `41d1421be0e5fd0c6f9ef7e6f0e93922d55db27eaa4e906c845440ff50a67319`. The portable build has a separate executable hash, `e4577fe1580ce3e2455f1c04b5e703743b09fbdbcc1b120faea81ab523b26704`. Both archives carry a signed `SHA256SUMS`; verify it with your existing trusted LKCT release public key, then verify the archive contents.

Keep the whole extracted directory. Use `run-lajktod` on Ubuntu 24.04 or `lajkto-node` from the portable archive. If upgrading an existing deployment, stop its old daemon, take a consistent snapshot, switch the executable to the appropriate launcher and keep the original service settings and data directory. Verify the synchronized tip and the reported schedule with the [local daemon check](../pool-r2/check-node.py) before reconnecting the pool. Your existing CoreMining or Miningcore backend can continue using its existing daemon RPC endpoint. The signed packages above contain the daemon and runtime, with wallet RPC operated separately.

## Wallet-managed node installation

LKCT Wallet R20 for Linux includes the signed PQ node. The supported Linux packages are [Ubuntu 22.04+](https://lajkto.eu/lkct/downloads/LKCT-Wallet-R20-Ubuntu22.04-amd64.deb) and [Debian 11 Legacy](https://lajkto.eu/lkct/downloads/LKCT-Wallet-R20-Debian11-Legacy-amd64.deb). Android users can install the [signed ARM64 companion node](https://lajkto.eu/lkct/downloads/nodes/LKCT-Node-v1.2-PQ-d01a6266b-Android-arm64.apk) using the existing node app's signing track, or follow the installation flow in R20. Preserve the existing wallet files and cached chain data.

The [historical Windows r2 package](lkct-v1.2-r2-production.md) predates the PQ add-on. Use the signed Linux operator build for production checking of the PQ rule set.

## Independent pools

Use the [pool kit in English](../pool-r2/README.md), [Czech](../pool-r2/README.cs.md) or [German](../pool-r2/README.de.md) for private local RPC, optional Miningcore integration and PPLNS or SOLO setup. The template starts with automatic payouts disabled. Validate accepted jobs, submitted blocks and payout compatibility in your own environment before enabling real payouts.
