# LKCT Wallet R18 for Android — mobile mining profiles and recipient tools

## Česky

R18 (versionCode 26) je aktualizace pro Android ARM64, vydaná ve dvou původních podpisových řadách: R7/R8/R8a a 22. září. Použijte aktualizaci odpovídající již nainstalované aplikaci. Kvůli neshodě podpisu neodinstalovávejte existující peněženku; před aktualizací si bezpečně zálohujte obnovovací údaje.

Těžba RandomX nyní nabízí Auto, Light, Balanced, Fast a Turbo. Light režimy používají JIT, pokud jej zařízení podporuje; Fast a Turbo mohou použít plný paměťový dataset. Aplikace rozhoduje podle skutečně dostupné RAM a rezervy pro systém, respektuje nižší uživatelský limit a ukazuje skutečně zvolený režim. Při nedostatku paměti nebo zvýšeném tepelném omezení sníží zátěž nebo těžbu zastaví. Příprava probíhá mimo rozhraní, zobrazuje průběh a lze ji zrušit. Nedostupný teplotní údaj je označen jako neznámý.

Součástí jsou šifrovaný adresář příjemců, šifrované zprávy k platbám s trvalým opakováním doručení, bezpečné zamykání zpráv a počet potvrzení přímo v historii. Opakování doručení zprávy neposílá peníze znovu. Příjemce musí kompatibilní peněženku jednou otevřít, aby zaregistroval svůj příjmový klíč.

Sestavení APK, shodné výsledky skutečného RandomX výpočtu a kontroly životního cyklu mineru prošly. Dlouhodobá teplotní zkouška ani benchmark na fyzickém telefonu nebyly provedeny; vydání neslibuje konkrétní rychlost těžby. Desktopové vydání zůstává R17.1.

## English

R18 (versionCode 26) updates the Android ARM64 wallet in both original signing tracks: R7/R8/R8a and 22 September. Use the update matching the installed application. Do not uninstall an existing wallet to bypass a signature mismatch; securely back up recovery information before upgrading.

RandomX mining now offers Auto, Light, Balanced, Fast and Turbo. Light profiles use JIT where available; Fast and Turbo can use the full memory dataset. Admission uses actual available RAM and a system reserve, lower user limits are preserved, and the wallet shows the mode actually running. Low memory or increased thermal throttling reduces load or stops mining. Preparation runs outside the interface, reports progress and can be cancelled. Unavailable thermal readings are shown as unknown.

The release also includes an encrypted recipient address book, encrypted payment messages with durable delivery retries, secure message-session locking and confirmation counts directly in transaction history. Retrying message delivery never sends funds again. A recipient must open a compatible wallet once to register the receiving key.

APK builds, real RandomX hash equivalence and miner lifecycle checks passed. No sustained thermal test or hashrate benchmark has been performed on a physical phone; this release promises no particular mining speed. The desktop release remains R17.1.

## Deutsch

R18 (versionCode 26) aktualisiert die Android-ARM64-Wallet in beiden ursprünglichen Signaturreihen: R7/R8/R8a und 22. September. Verwenden Sie das zur installierten Anwendung passende Update. Deinstallieren Sie eine bestehende Wallet nicht, um eine abweichende Signatur zu umgehen; sichern Sie die Wiederherstellungsdaten vor dem Update.

RandomX bietet jetzt Auto, Light, Balanced, Fast und Turbo. Light-Profile verwenden JIT, soweit verfügbar; Fast und Turbo können den vollständigen Speicherdatensatz verwenden. Die Freigabe berücksichtigt den tatsächlich verfügbaren RAM und eine Systemreserve. Niedrigere Benutzerlimits bleiben erhalten, und die Wallet zeigt den tatsächlich laufenden Modus an. Speichermangel oder stärkere thermische Drosselung verringern die Last oder stoppen das Mining. Die Vorbereitung läuft außerhalb der Benutzeroberfläche, zeigt den Fortschritt und kann abgebrochen werden. Nicht verfügbare Temperaturinformationen werden als unbekannt angezeigt.

Enthalten sind außerdem ein verschlüsseltes Empfängeradressbuch, verschlüsselte Zahlungsnachrichten mit dauerhaften Zustellungswiederholungen, sicheres Sperren von Nachrichtensitzungen und die Bestätigungszahl direkt im Transaktionsverlauf. Erneute Nachrichtenzustellung versendet kein weiteres Geld. Der Empfänger muss eine kompatible Wallet einmal öffnen, um den Empfangsschlüssel zu registrieren.

APK-Builds, übereinstimmende echte RandomX-Hashes und Tests des Miner-Lebenszyklus waren erfolgreich. Ein längerer Temperaturtest oder Hashrate-Benchmark auf einem physischen Telefon wurde nicht durchgeführt; eine bestimmte Mining-Geschwindigkeit wird nicht versprochen. Die Desktop-Version bleibt R17.1.
