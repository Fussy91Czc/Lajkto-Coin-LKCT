# LKCT Wallet R24 Linux (revision 32)

Published 12 December 2026 for all four Linux variants. Windows R23 and Android R22 remain current while final R24 checks are incomplete. Linux packages passed isolated launch and signed bundled-node checks on Ubuntu 22.04 and Debian 11. All four public HTTPS hashes and Ed25519 signatures verified. Full in-place upgrades and funded remote PQ migration have not been retested.

LKCT Wallet R24 / revision 32

CS
Vlastní uzel není podmínkou PQ ochrany. Oficiální HTTPS uzel LAJKTO lze použít pro PQ migraci, ověřování a chráněné platby. Ověření identity, genesis, pravidel v17 a společného tipu zůstává povinné. Opravena obsluha důvěry přesného místního TLS certifikátu; plošné vypnutí TLS není povoleno.
Přehled zobrazuje celkovou jistinu otevřených stakingových pozic a jednotlivé termíny. Zbývající dny jsou počítány z ověřeného konsenzuálního času a zaokrouhleny nahoru. Neověřený stav není nula. Detail ukazuje sjednanou odměnu a částku při splatnosti před poplatkem za výběr. Potvrzené stakingové vklady a výběry jsou rozpoznávány podle skutečných transakcí peněženky.
Pravidla v17, genesis, sazby a uzel 12003 se nemění. Při aktualizaci zachovej klíče a data.

EN
Own-node hosting is optional for PQ protection. The official LAJKTO HTTPS node can be used for migration, verification and protected payments; strict identity, genesis, v17 policy and matching scanned tip checks remain. Local certificate trust is limited to the exact managed TLS identity.
Overview shows total open staking principal and individual terms. Remaining days use verified consensus time rounded upward, not a block-count estimate. Unknown amounts are not zero. Details show the agreed reward and maturity payout before the withdrawal fee. Confirmed staking deposits and withdrawals are identified from the wallet's actual transactions.
No change to v17 rules, genesis, rates or node 12003. Preserve wallet keys and data.

DE
Ein eigener Knoten ist für den PQ-Schutz optional. Der offizielle HTTPS-Knoten von LAJKTO kann für Migration, Prüfung und geschützte Zahlungen verwendet werden. Identität, Genesis, v17-Regeln und übereinstimmender Wallet-Tip werden weiterhin strikt geprüft. Das lokale TLS-Zertifikat wird ausschließlich anhand der exakten verwalteten Identität akzeptiert.
Die Übersicht zeigt die offene Staking-Gesamteinlage und Laufzeiten. Resttage basieren auf der verifizierten Konsenszeit und werden aufgerundet. Ungeprüfte Werte sind nicht null. Details zeigen vereinbarte Prämie und Betrag bei Fälligkeit vor Auszahlungsgebühr. Bestätigte Staking-Einlagen und Auszahlungen werden anhand tatsächlicher Wallet-Transaktionen erkannt.
v17-Regeln, Genesis, Zinssätze und Knoten 12003 unverändert. Schlüssel und Wallet-Daten behalten.

CS: Sjednocený štít ověřuje chráněné prostředky i přes oficiální uzel. Rozpracovaný PQ sken navazuje na ověřené celé bloky; potvrzení aktuálního zůstatku vždy vyžaduje shodný tip.
EN: The unified shield verifies protected funds through the official node. Interrupted PQ scans reuse complete-block checkpoints; current-balance confirmation still requires a matching tip.
DE: Das einheitliche Schild prüft geschützte Mittel auch über den offiziellen Knoten. Unterbrochene PQ-Scans verwenden vollständige Block-Checkpoints; aktuelles Guthaben erfordert einen übereinstimmenden Tip.

[Official downloads](https://lajkto.eu/lkct/download.html)
