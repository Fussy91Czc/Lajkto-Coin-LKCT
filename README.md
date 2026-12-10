# Lajkto Coin Technology (LKCT)

Official public repository for **LKCT**, an independent CryptoNote-derived blockchain using RandomX Proof of Work.

[Official website](https://lajkto.eu/lkct/) · [Downloads](https://lajkto.eu/lkct/download.html) · [GitHub Releases](https://github.com/Fussy91Czc/Lajkto-Coin-LKCT/releases) · [Mining pool](https://lajkto.eu/pool/lkct.php) · [Telegram](https://t.me/LajkToOfficial)

## Current release — start here

**10 December 2026** · **LKCT Wallet R20** is available for Android ARM64 and Linux x86_64. The Windows wallet remains on R17.1.

The official mainnet node runs **`0.18.5.1-d01a6266b`**. Protocol v17, staking and the public-amount post-quantum rules apply from **block 100,000**. See the [current network status](https://lajkto.eu/postquantum/).

| I want to… | Where to go |
| --- | --- |
| Run or upgrade a full node | [Production node and verification](docs/lkct-v1.2-pq-production.md) · [Signed operator packages](https://github.com/Fussy91Czc/Lajkto-Coin-LKCT/releases/tag/v1.2-operator-pq-100000) |
| Download or update a wallet | [Current wallet downloads](#wallet-downloads) |
| Install a node inside my wallet | [Wallet-managed installation](docs/lkct-v1.2-pq-production.md#wallet-managed-node-installation) |
| Mine LKCT | [PPLNS / SOLO / mobile mining](#mine-lkct) |
| Operate my own mining pool | [Pool setup kit](pool-r2/README.md) · [CZ](pool-r2/README.cs.md) · [DE](pool-r2/README.de.md) · [ZIP](https://github.com/Fussy91Czc/Lajkto-Coin-LKCT/releases/download/v1.2-operator-pq-100000/LKCT-Pool-v1.2-PQ-100000-Starter-Kit.zip) |
| Integrate a mining directory | [Public JSON API](https://lajkto.eu/pool/lkct-stats.php) · [Integration guide](https://lajkto.eu/lkct/developers.html#api) |
| Understand consensus and staking | [Monetary policy](#monetary-policy) · [Original v1.2 proposal](docs/lkct-policy-v1.2-plan.md) |
| View project history | [Milestones and historical releases](docs/MILESTONES.md) |

## Wallet downloads

**R20** includes post-quantum backup, migration and protected payment for Android and Linux. Migration and payment require explicit confirmation. Protected transaction amounts are public. Keep the existing wallet files, keys and synchronization cache while updating.

| Platform / signing track | Current offered wallet | Download |
| --- | --- | --- |
| Windows x64 | R17.1, revision 25 | [ZIP](https://lajkto.eu/lkct/downloads/LKCT-Wallet-Windows-x64-R17.1.zip) |
| Ubuntu 22.04+ x64 | R20, revision 28 | [Signed DEB](https://lajkto.eu/lkct/downloads/LKCT-Wallet-R20-Ubuntu22.04-amd64.deb) |
| Debian 11 Legacy x64 | R20, revision 28 | [Signed DEB](https://lajkto.eu/lkct/downloads/LKCT-Wallet-R20-Debian11-Legacy-amd64.deb) |
| Android ARM64, R7/R8/R8a signing track | R20, versionCode 28 | [Official APK update](https://lajkto.eu/lkct/android-wallet-download.php?track=r7) |
| Android ARM64, 22 September signing track | R20, versionCode 28 | [Official APK update](https://lajkto.eu/lkct/android-wallet-download.php?track=september) |

[R20 release notes](https://lajkto.eu/lkct/downloads/LKCT-Wallet-R20-Release-Notes.txt) · [R20 checksums](https://lajkto.eu/lkct/downloads/LKCT-Wallet-R20-SHA256SUMS.txt) · [Android signing-aware update feed](https://lajkto.eu/lkct/downloads/android-wallet-updates.json)

### Previous wallet versions

| Platform | Version | Downloads |
| --- | --- | --- |
| Windows and Linux x64 | R17.1 | [GitHub](https://github.com/Fussy91Czc/Lajkto-Coin-LKCT/releases/tag/wallet-r17.1) |
| Android ARM64, both signing tracks | R19 | [GitHub](https://github.com/Fussy91Czc/Lajkto-Coin-LKCT/releases/tag/wallet-android-r19) |
| Android ARM64, both signing tracks | R18 | [GitHub](https://github.com/Fussy91Czc/Lajkto-Coin-LKCT/releases/tag/wallet-android-r18) · [Website](https://lajkto.eu/lkct/archive/#android-r18) |
| Android ARM64, both signing tracks | R16 | [GitHub](https://github.com/Fussy91Czc/Lajkto-Coin-LKCT/releases/tag/wallet-android-r16) · [Website](https://lajkto.eu/lkct/archive/#android-r16) |
| Android ARM64, R7/R8/R8a track | R13 | [GitHub](https://github.com/Fussy91Czc/Lajkto-Coin-LKCT/releases/tag/v1.2-android-r13) · [Website](https://lajkto.eu/lkct/archive/#android-r13) |
| Windows and Linux x64 | R15 | [GitHub](https://github.com/Fussy91Czc/Lajkto-Coin-LKCT/releases/tag/wallet-r15) · [Website](https://lajkto.eu/lkct/archive/#r15) |

[Website archive](https://lajkto.eu/lkct/archive/) · [All releases on GitHub](https://github.com/Fussy91Czc/Lajkto-Coin-LKCT/releases)

For node hosting in a compatible wallet, see [wallet-managed installation](docs/lkct-v1.2-pq-production.md#wallet-managed-node-installation).

## Mine LKCT

Official RandomX Stratum endpoints:

| Mode | Address |
| --- | --- |
| PPLNS | `stratum+tcp://lajkto.eu:4450` |
| SOLO | `stratum+tcp://lajkto.eu:4451` |
| Mobile PPLNS | `stratum+tcp://lajkto.eu:4452` |

Use your own valid LKCT receiving address with a compatible RandomX miner. For your **own independent pool**, use the [PPLNS/SOLO operator starter kit](pool-r2/README.md), not the production LAJKTO addresses or private configuration. The template starts locally with automated payouts disabled; fresh-host deployment and post-fork payouts still require testing.

## Monetary policy

| Parameter | Before block 100,000 | From block 100,000 |
| --- | --- | --- |
| Founder allocation | 15 million LKCT | Unchanged |
| Original mining allocation | 85 million LKCT | Unchanged |
| Initial mining reward / halving | 20 LKCT / 2,125,000 blocks | Original schedule preserved |
| Target block interval | 60 seconds | 60 seconds |
| Difficulty window | 720 blocks | 60 blocks |
| Voluntary staking reward reserve | Not active | Up to 200 million LKCT |
| Permanent security subsidy | None | 0.75 LKCT/block only after original mining allocation exhaustion |

Precision is eight decimal places. The post-activation staking reward reserve caps reward promises. After permanent security emission starts there is no fixed total supply cap. See the [production release](docs/lkct-v1.2-pq-production.md) and the [original proposal](docs/lkct-policy-v1.2-plan.md). All operators should upgrade before the fixed activation height.

## Repository layout

| Directory / file | Purpose |
| --- | --- |
| `docs/` | Production release notes, historical proposal, milestones, public media and project vision |
| `pool-r2/` | Current operator kit with daemon check, Miningcore compatibility patch, coin definition and example configuration |
| `src/` | Selected, historical consensus and genesis source snapshot; not a complete buildable r2 node tree |
| `tools/` | Published monetary-policy audit tooling for the source snapshot |
| `wallet-releases/` | Reviewed desktop and Android release manifests and multilingual release notes |
| `scripts/mirror-wallet-release.py` | Exact-size and SHA-256 verification for immutable release mirrors |
| [PUBLICATION_SCOPE.md](PUBLICATION_SCOPE.md) | Public/private source boundary |
| [SECURITY.md](SECURITY.md) | Security guidance and reporting |
| [UPSTREAM.md](UPSTREAM.md), [LICENSE](LICENSE) | Upstream attribution and licensing |

GitHub Releases retains historical package names for traceability. The current-release table identifies the recommended node and wallet for each supported platform.

## Lajkto Fox 🦊

**What does the fox say? LAJKTO!**

Meet **Lajkto Fox**, the official LKCT community mascot. The fox represents the playful side of the project alongside its technical documentation and independent RandomX CPU mining network.

![Lajkto Fox, official LKCT community mascot](https://lajkto.eu/lkct/assets/lajkto-fox-blue.png)

[Meet Lajkto Fox on the official website](https://lajkto.eu/lkct/#lajkto-fox)

*The mascot is community artwork, not a promise of market value, returns or exchange listing.*

## Publication boundary

This is **not a dump of the entire internal development tree**.

Experimental and service-layer work such as storage architecture, advertising/content systems, internal deployment infrastructure, private operational runbooks, unpublished roadmap material, credentials, backend configuration and other non-consensus research are intentionally excluded.

That boundary is deliberate: consensus behavior should be inspectable, while unrelated unpublished product research does not need to be exposed merely to demonstrate blockchain transparency.

See [PUBLICATION_SCOPE.md](PUBLICATION_SCOPE.md).

## Upstream

LKCT contains substantial software originating from the Monero Project, CryptoNote developers and other upstream projects.

The published upstream-derived files retain their original copyright notices and licensing terms. See [LICENSE](LICENSE) and the headers of individual source files.

This repository does not claim ownership of upstream Monero/CryptoNote work.

## Security

Do not place wallet seeds, private spend/view keys, exchange credentials, RPC passwords, server secrets or other private material in issues or pull requests.

See [SECURITY.md](SECURITY.md).

## Status

LKCT is an actively developed project. Publication of a source file here means that file has been selected for public technical inspection. It does not mean every experimental LKCT component has been published or that unpublished components are covered by the same license.
