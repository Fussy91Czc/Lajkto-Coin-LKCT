# LKCT v1.2 – PPLNS / SOLO pool setup

Release: 10 December 2026. Install node `0.18.5.1-d01a6266b` before **block 100,000**, when protocol v17 and the public-amount post-quantum rules take effect. An existing pool can keep its backend, chain data, payout wallet and database. These daemon upgrade steps also apply to CoreMining and other backends.

This starter kit contains a standalone coin definition, a credential-free Miningcore configuration, selected LKCT compatibility patches against Miningcore commit `171a262a3f7861bbb54178d385806b9afebcb0af`, and build instructions. The public configuration starts on loopback with automated payouts disabled. It is not a ready-to-run copy of the production LAJKTO pool or a guarantee of payout safety. The existing Miningcore base uses .NET 6, which is out of support; review dependencies and migrate to a supported runtime before public production use.

## 1. Install the signed v17 node

Download the signed archive for your Linux x86_64 host. Use your already trusted LKCT release public key. If you have its fingerprint, check the SHA-256 of the DER-encoded public key against that fingerprint before use. The project key fingerprint is `d15136fe5b1165bb8742ff22fea0090f021acd0dbcd412e5092b70b4228690d6`.

| Host | Signed ZIP | Outer ZIP SHA-256 |
| --- | --- | --- |
| Ubuntu 24.04 x86_64 | [Download](https://lajkto.eu/lkct/downloads/LKCT-Node-PQ-100000-Linux-x86_64-signed.zip) | `bc370a8dbc256ec0c5030ef0128a9c540d644918bdb79c16e818196a3882a3d5` |
| Ubuntu 22.04 / Debian 11 x86_64 | [Download](https://lajkto.eu/lkct/downloads/LKCT-Node-PQ-100000-Linux-Ubuntu22.04-Debian11-x86_64-signed.zip) | `8ae1a4060bf0078e381fd74660b805b11a718df1e157d5fc571d6a2fc6c7da3a` |

Extract the outer ZIP in a clean directory. Verify and extract the inner archive for your platform. The Ed25519 command uses OpenSSL 3.x. If Debian 11 only provides OpenSSL 1.1.1, verify the release on a trusted system with OpenSSL 3.x before transferring it to the node host.
```sh
openssl pkeyutl -verify -pubin -inkey /path/to/trusted-release-public.pem -rawin -in SHA256SUMS -sigfile SHA256SUMS.sig
sha256sum --strict -c SHA256SUMS

# Ubuntu 24.04
tar -xzf LKCT-Node-PQ-100000-Linux-x86_64.tar.gz
./LKCT-Node-PQ-100000-Linux-x86_64/run-lajktod --lkct-release-info

# Ubuntu 22.04 / Debian 11
tar -xzf LKCT-Node-PQ-100000-Linux-Ubuntu22.04-Debian11-x86_64.tar.gz
./LKCT-Node-PQ-100000-Linux-Ubuntu22.04-Debian11-x86_64/lajkto-node --lkct-release-info
```
The probe should report `mainnet_ready=true`, version `0.18.5.1-d01a6266b`, `activation_height=100000`, and the original mainnet genesis. Keep the launcher and its full directory together so the bundled libraries are available.

For an **existing pool**, pause payout processing and prevent its backend from submitting work while the daemon is stopped. Stop the old daemon cleanly, take a consistent snapshot of its data directory and retain its binary, configuration and wallet recovery material. Point the service to the absolute path of the new platform launcher, preserving its arguments, original data directory, service user, P2P settings and private RPC endpoint and credentials. Only one daemon may open the database. Start the new service and wait for synchronization before reconnecting the pool. Retain the existing wallet RPC, payout address, accounting and Stratum configuration.

For a **new** node, run as a dedicated non-root user. Set `LKCT_NODE` to the absolute path of the platform launcher above.
```sh
mkdir -p "$HOME/.lkct-pool/chain"
"$LKCT_NODE" --data-dir "$HOME/.lkct-pool/chain" --p2p-bind-ip 0.0.0.0 --p2p-bind-port 31780 --rpc-bind-ip 127.0.0.1 --rpc-bind-port 31781 --zmq-rpc-bind-ip 127.0.0.1 --zmq-rpc-bind-port 31782 --add-priority-node seed.lajkto.eu:31780 --no-igd --check-updates disabled --non-interactive
```

Check mainnet genesis, synchronization, the v17/PQ schedule and optionally the next block template. The check is read-only. Add `--rpc-user YOUR_RPC_USER` if local RPC uses Digest authentication. Use the actual RPC port and an existing public pool address.
```sh
python3 check-node.py --rpc-port 31781
python3 check-node.py --rpc-port 31781 --pool-address YOUR_LKCT_POOL_ADDRESS
```
Compare the tip hash with a trusted mainnet peer or the [official explorer](https://lajkto.eu/lkct/explorer/). The next template uses major version 16 below height 100,000 and major version 17 from that height. Verify accepted Stratum shares and payout wallet synchronization after reconnecting.

## 2. Dedicated pool wallet and wallet RPC

Skip wallet creation for an existing pool. The signed PQ daemon ZIPs contain the daemon and its runtime. To set up a new pool wallet, obtain the separately signed wallet CLI and wallet RPC from the [r2 operator archive](https://github.com/Fussy91Czc/Lajkto-Coin-LKCT/releases/tag/v1.2-operator-r2). Verify that archive with the same trusted key and use its two wallet tools with the PQ daemon. Set a strong password locally and back up the seed offline. Use the public address in both pool configurations.
```sh
umask 077
mkdir -p "$HOME/.lkct-pool/wallet"
node-r2/bin/lajkto-wallet-cli --generate-new-wallet "$HOME/.lkct-pool/wallet/pool" --daemon-address 127.0.0.1:31781
```
Exit the CLI before starting the wallet RPC. Create a mode-0600 wallet RPC configuration file and a separate mode-0600 password file containing the wallet password, locally. Use actual absolute paths. Example config keys:
```ini
wallet-file=/absolute/path/to/pool
password-file=/absolute/path/to/wallet-password-file
daemon-address=127.0.0.1:31781
trusted-daemon=1
rpc-bind-ip=127.0.0.1
rpc-bind-port=31790
disable-rpc-login=1
non-interactive=1
```
Start:
```sh
node-r2/bin/monero-wallet-rpc --config-file /absolute/path/to/wallet-rpc.conf
```
The pinned Miningcore RPC client uses Basic authentication; this example follows the tested dedicated-host deployment with wallet RPC bound to loopback and RPC login disabled. Use only on an isolated, trusted host with no untrusted local users or services. Never expose either RPC port, including via a reverse proxy. For shared hosts use a reviewed authentication-compatible RPC gateway and access isolation instead. Wait for wallet synchronization. The example shares one dedicated payout wallet across two pool IDs managed by a single Miningcore process, as in our tested deployment; use separate wallets and RPCs if isolating funds.

## 3. Miningcore and PostgreSQL

Use an isolated Linux x64 build machine. Install PostgreSQL and the build prerequisites for the selected Miningcore revision (C/C++ compiler, CMake, git, make, Boost, OpenSSL, libsodium, ZeroMQ and the required .NET SDK). Pin the upstream source:
```sh
git clone https://github.com/oliverw/miningcore.git
cd miningcore
git checkout --detach 171a262a3f7861bbb54178d385806b9afebcb0af
git apply --check /absolute/path/to/kit/miningcore-lkct.patch
git apply /absolute/path/to/kit/miningcore-lkct.patch
cp /absolute/path/to/kit/build-libs-lkct.sh src/Miningcore/build-libs-linux.sh
chmod +x src/Miningcore/build-libs-linux.sh
dotnet publish src/Miningcore/Miningcore.csproj -c Release --framework net6.0 -o "$PWD/build-lkct"
```
The source kit contains the LKCT low-difficulty target correction, native compilation include fix and selected wallet payout compatibility changes. The native build helper builds CryptoNote, CryptoNight and RandomX v1.1.10 locally for the build CPU. Do not use this build for other algorithms or assume CPU-specific libraries are portable. This public source kit has not yet been independently rebuilt on a fresh host.

Create a separate database and role; set the password interactively rather than in shell history:
```sh
sudo -u postgres createuser --pwprompt lkctpool
sudo -u postgres createdb -O lkctpool lkctpool
psql -h 127.0.0.1 -U lkctpool -d lkctpool -f src/Miningcore/Persistence/Postgres/Scripts/createdb.sql
```
Run the schema only on a new database. Existing installations need a backup and schema review first. Do not expose PostgreSQL publicly.

Copy the kit's `lkct-coins.json` and `miningcore.example.json` into a private working directory, and make a private `miningcore.json` from the template. Replace **all** REPLACE_ placeholders with your own public pool address and PostgreSQL password. Set coinTemplates to the actual path of lkct-coins.json. The template has no fee recipients; set your own transparent fee policy if needed. Keep separate pool IDs and payout schemes. Keep the minimum payout and peer checks appropriate to your deployment; the example uses 20 LKCT and 3 peers.

Run from the directory containing the config and coin definition:
```sh
chmod 600 miningcore.json
dotnet /absolute/path/to/miningcore/build-lkct/Miningcore.dll -c miningcore.json
```
The template initially binds the API and all three Stratum ports to localhost. It has automatic payments disabled at both global and pool level. Check log output, node height and jobs before exposing any port.

## 4. Mine on your own pool

Use XMRig RandomX (rx/0). Replace YOUR_LKCT_ADDRESS with a valid receiving address. With the initial loopback config, run the miner on the pool host:
```sh
xmrig -a rx/0 -o 127.0.0.1:4450 -u YOUR_LKCT_ADDRESS.worker1 -p x
xmrig -a rx/0 -o 127.0.0.1:4451 -u YOUR_LKCT_ADDRESS.worker1 -p x
xmrig -a rx/0 -o 127.0.0.1:4452 -u YOUR_LKCT_ADDRESS.mobile -p x
```
Choose one command, not all three for the same worker. PPLNS 4450 shares rewards according to the PPLNS window. SOLO 4451 credits the finder of a confirmed block (subject to any configured fee); Miningcore records and pays balances, rather than paying directly in coinbase to the individual miner. Mobile PPLNS 4452 uses fixed difficulty 100. A share is not a found block.

The official LAJKTO pool uses the same three ports at `lajkto.eu`. When operating your own public pool, replace loopback Stratum bind addresses with the intended interface and use your own hostname in the miner command. Open only the intended Stratum TCP ports and, if desired, node P2P 31780. Do not publish wallet RPC, daemon RPC, PostgreSQL or administrative API.

## 5. Before real payouts or public launch

- Verify the signed PQ node, canonical chain tip, peer connectivity and wallet synchronization. Check your backend for accepted work around the v17 change. Validate payout compatibility before enabling live automated payouts.
- Test PPLNS and SOLO with an isolated database and wallet, accepted shares, block acceptance, maturity, reorg/orphan handling, and exactly-once payout accounting, including large fragmented payouts and interruption/recovery. Use an isolated test network for deliberately generated blocks. Never force artificial production difficulty.
- Confirm backups and recovery, correct operator payout address, fee policy, access controls, sufficient peer connectivity and accounting reconciliation.
- Only then deliberately enable paymentProcessing.enabled globally and for the intended pools, after stopping the test instance and reviewing the private configuration. Never run two payment processors against the same wallet/database.
- Monitor block and payment status, and retain the established consensus activation height 100000.

## Evidence and limitations

The production LAJKTO pool uses the PQ daemon. Isolated tests verified the v17 boundary and confirmed PQ migration and protected payment in subsequent blocks. The earlier three-port Stratum test recorded 26 accepted shares using the existing LAJKTO Miningcore build. Rebuild and test this public starter kit in your own environment before real payouts.

Node releases: https://lajkto.eu/lkct/download.html#operator-node
Public pool: https://lajkto.eu/pool/lkct.php
