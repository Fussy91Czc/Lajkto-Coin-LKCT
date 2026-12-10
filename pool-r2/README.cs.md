# Vlastní LKCT pool – PPLNS a SOLO

**LKCT v1.2 `0.18.5.1-d01a6266b`, protokol v17 a postkvantová pravidla od bloku 100 000.** Uzel můžeš aktualizovat s vlastním backendem, včetně CoreMining.

Podrobný příkazový návod: [README.md](README.md). Konfigurace [miningcore.example.json](miningcore.example.json) obsahuje PPLNS (4450), SOLO (4451) a mobilní PPLNS (4452). [lkct-coins.json](lkct-coins.json) definuje RandomX, přesnost 8 desetinných míst a adresní prefixy LKCT. Přiložená oprava je určená přesně pro uvedenou revizi Miningcore.

1. Stáhni [podepsaný uzel pro Ubuntu 24.04](https://lajkto.eu/lkct/downloads/LKCT-Node-PQ-100000-Linux-x86_64-signed.zip) nebo [přenosný uzel pro Ubuntu 22.04 a Debian 11](https://lajkto.eu/lkct/downloads/LKCT-Node-PQ-100000-Linux-Ubuntu22.04-Debian11-x86_64-signed.zip). Ověř podpis pomocí OpenSSL 3 a důvěryhodného klíče, potom zkontroluj SHA-256. Spouštěč je `run-lajktod` pro Ubuntu 24.04 a `lajkto-node` pro přenosný balík.
2. U stávajícího poolu pozastav výplaty, ukonči starý uzel, zazálohuj jeho data a nahraď cestu ke spouštěči. Předej původní parametry včetně datového adresáře a přístupu k RPC. Peněženku, wallet RPC, konfiguraci poolu a účetnictví zachovej. Po synchronizaci spusť `python3 check-node.py --rpc-port 31781` nebo použij vlastní lokální RPC port. Volba `--pool-address` ověří i šablonu bloku.
3. Pro nový pool nastav samostatnou poolovou peněženku a wallet RPC na 127.0.0.1:31790. Zálohuj seed offline. RPC uzlu a peněženky ponech neveřejné. Ověřená ukázka používá wallet RPC bez přihlášení výhradně na loopbacku na izolovaném důvěryhodném serveru.
4. Pro novou instalaci Miningcore aplikuj patch, založ vlastní PostgreSQL databázi a doplň konfiguraci podle příkazového návodu. Po spuštění ověř přidělování úloh a přijaté shares. Šablona má automatické výplaty vypnuté.
5. Před zapnutím výplat otestuj bloky, výplaty a obnovu po chybě v izolovaném prostředí. Základ přiložené konfigurace Miningcore používá nepodporovaný .NET 6. Před veřejným provozem prověř podporovanou verzi runtime.

```sh
# PPLNS
xmrig -a rx/0 -o 127.0.0.1:4450 -u TVOJE_LKCT_ADRESA.worker1 -p x
# SOLO
xmrig -a rx/0 -o 127.0.0.1:4451 -u TVOJE_LKCT_ADRESA.worker1 -p x
# Mobilní PPLNS
xmrig -a rx/0 -o 127.0.0.1:4452 -u TVOJE_LKCT_ADRESA.mobile -p x
```

Vyber jeden režim. Pro těžbu na našem poolu nahraď 127.0.0.1 za lajkto.eu. Pro vlastní veřejný pool použij vlastní doménu a správně nastav Stratum rozhraní a firewall.

Produkční LAJKTO pool používá nový PQ uzel. Hranice v17, migrace i chráněná platba prošly v izolovaném testu. Před skutečnými výplatami ověř kompatibilitu svého backendu a peněženky.
