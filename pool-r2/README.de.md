# Eigener LKCT-Mining-Pool – PPLNS und SOLO

**LKCT v1.2 `0.18.5.1-d01a6266b`, Protokoll v17 und Postquanten-Regeln ab Block 100.000.** Das Node-Upgrade funktioniert mit einem bestehenden Pool-Backend, einschließlich CoreMining.

Vollständige Befehle: [README.md](README.md). Die [Beispielkonfiguration](miningcore.example.json) enthält PPLNS (4450), SOLO (4451) und mobiles PPLNS (4452). Die [Coin-Definition](lkct-coins.json) enthält RandomX, acht Dezimalstellen und die LKCT-Adresspräfixe. Der Patch ist an die dokumentierte Miningcore-Revision gebunden.

1. Den [signierten Node für Ubuntu 24.04](https://lajkto.eu/lkct/downloads/LKCT-Node-PQ-100000-Linux-x86_64-signed.zip) oder das [portable Paket für Ubuntu 22.04 und Debian 11](https://lajkto.eu/lkct/downloads/LKCT-Node-PQ-100000-Linux-Ubuntu22.04-Debian11-x86_64-signed.zip) herunterladen. Signatur mit OpenSSL 3 und dem vertrauenswürdigen Release-Schlüssel prüfen, danach die SHA-256-Prüfsummen kontrollieren. Ubuntu 24.04 verwendet `run-lajktod`, das portable Paket `lajkto-node`.
2. Beim Upgrade Auszahlungen pausieren, den alten Node beenden und die Daten sichern. Den Pfad zum bisherigen Programm durch den neuen Starter ersetzen und alle bisherigen Parameter einschließlich Datenverzeichnis und RPC-Zugang beibehalten. Pool-Wallet, Wallet-RPC, Pool-Konfiguration und Buchhaltung weiterverwenden. Nach der Synchronisierung `python3 check-node.py --rpc-port 31781` am eigenen lokalen RPC-Port ausführen. `--pool-address` prüft zusätzlich eine Blockvorlage.
3. Für einen neuen Pool eine separate Wallet einrichten, Seed offline sichern und Wallet-RPC auf 127.0.0.1:31790 betreiben. Node- und Wallet-RPC bleiben privat. Das geprüfte Beispiel verwendet Wallet-RPC ohne Login ausschließlich auf Loopback eines isolierten, vertrauenswürdigen Hosts.
4. Bei einer neuen Miningcore-Installation den Patch anwenden, eine eigene PostgreSQL-Datenbank einrichten und eine private Konfigurationskopie anlegen. Jobs und akzeptierte Shares prüfen. Die automatischen Auszahlungen bleiben in der Vorlage ausgeschaltet.
5. Blöcke, Auszahlungen und Wiederherstellung isoliert testen, bevor Auszahlungen aktiviert werden. Die Miningcore-Basis verwendet .NET 6 ohne regulären Support. Vor dem öffentlichen Betrieb eine unterstützte Laufzeit prüfen.

```sh
# PPLNS
xmrig -a rx/0 -o 127.0.0.1:4450 -u DEINE_LKCT_ADRESSE.worker1 -p x
# SOLO
xmrig -a rx/0 -o 127.0.0.1:4451 -u DEINE_LKCT_ADRESSE.worker1 -p x
# Mobiles PPLNS
xmrig -a rx/0 -o 127.0.0.1:4452 -u DEINE_LKCT_ADRESSE.mobile -p x
```

Einen Modus auswählen. Für den offiziellen Pool 127.0.0.1 durch lajkto.eu ersetzen. Für den eigenen öffentlichen Pool den eigenen Hostnamen und passende Stratum-Bindings verwenden.

Der LAJKTO-Pool verwendet den neuen PQ-Node. Die v17-Grenze, Migration und geschützte Zahlung wurden isoliert geprüft. Backends und Wallets vor echten Auszahlungen in der eigenen Umgebung testen.
