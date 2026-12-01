# LKCT Wallet R17.1 — recipient messages, address book and confirmations

## Česky

R17.1 opravuje zamykání zpráv: zamčení vyčistí zobrazený text a zneplatní staré síťové odpovědi. Odemčení stejné peněženky načte uložené zprávy znovu. Oprava prošla 14 skutečnými Qt regresními kontrolami včetně opožděné odpovědi po zamčení a odemčení.

R17.1 (revize 25) přidává adresář příjemců uložený v šifrované peněžence, šifrované zprávy příjemci navázané na konkrétní platbu a odolné opakování doručení zprávy. Opakování zprávy znovu neposílá peníze. Historie přímo zobrazuje počet potvrzení a při nedostupném uzlu označí stav jako neověřený. Zachovává opravu výběru výstupů z R16, zvukové platby a podporu vlastního podepsaného uzlu.

Windows ZIP a linuxové balíčky obsahují skutečně ověřený build R17.1. Při aktualizaci zachovejte původní soubor peněženky, soubor `.keys` a synchronizační cache. Zprávy vyžadují aktualizovanou peněženku na obou stranách a registraci příjemcova klíče při jejím otevření.

Android se publikuje samostatně až s ověřeným původním podpisem aplikace. Nové mobilní výkonové profily RandomX nejsou součástí tohoto desktopového vydání. Windows aplikace nemá Authenticode podpis. Automatický aktualizační kanál se přepíná až po ověření původního Ed25519 podpisu vydání.

## English

R17.1 fixes message-session locking: locking clears displayed plaintext and invalidates outstanding callbacks. Unlocking the same wallet reloads durable messages. Fourteen actual Qt regression checks cover delayed replies after lock/unlock and wallet switching.

R17.1 (revision 25) adds an encrypted recipient address book, encrypted recipient messages bound to the exact transaction, and durable message delivery retries. Message retries never send funds again. Transaction history shows confirmation counts directly and marks unavailable chain information as unverified. R16 output-selection fixes, audio payments and the signed local node are preserved.

The release includes verified Windows and Linux builds with the released wallet features. Keep the existing wallet, `.keys` file and synchronization cache when updating. Both parties need a message-capable wallet, and the recipient must open it once to register its public message key.

Android is published separately after verification with the original application signing identity. New mobile RandomX performance profiles are not part of this desktop release. Windows has no Authenticode signature. The automatic updater is promoted only after the original release Ed25519 signature has been verified.

## Deutsch

R17.1 korrigiert das Sperren von Nachrichtensitzungen: Klartextansichten werden geleert und ausstehende Antworten ungültig. Beim Entsperren derselben Wallet werden gespeicherte Nachrichten erneut geladen. Vierzehn tatsächliche Qt-Regressionstests prüfen auch verspätete Antworten und Wallet-Wechsel.

R17.1 (Revision 25) ergänzt ein verschlüsseltes Empfängeradressbuch, verschlüsselte Nachrichten zur jeweiligen Transaktion und wiederholbare Nachrichtenzustellung. Wiederholungen versenden keine zusätzliche Zahlung. Der Transaktionsverlauf zeigt die Bestätigungszahl direkt und kennzeichnet nicht verfügbare Blockchain-Daten als ungeprüft. Die Ausgangsauswahl aus R16, Audionachrichten und der signierte eigene Knoten bleiben erhalten.

Das Release enthält geprüfte Windows- und Linux-Pakete mit den veröffentlichten Wallet-Funktionen. Bestehende Wallet-, `.keys`- und Cache-Dateien bei der Aktualisierung behalten. Beide Seiten benötigen eine aktualisierte Wallet; der Empfänger muss sie einmal zur Registrierung seines öffentlichen Nachrichtenschlüssels öffnen.

Android folgt separat nach Prüfung der ursprünglichen App-Signatur. Neue mobile RandomX-Leistungsprofile sind nicht Bestandteil dieses Desktop-Releases. Die Windows-Anwendung besitzt keine Authenticode-Signatur. Der automatische Updatekanal wird erst nach Prüfung der ursprünglichen Ed25519-Release-Signatur umgestellt.
