# FilmCraft auf dem iPad installieren (mit einem Windows-PC)

Du brauchst: den Windows-PC, ein USB-Kabel, deine Apple-ID und die Datei `FilmCraft.ipa`.
Beim ersten Mal dauert es etwa 20 Minuten.

## 1. Datei holen

1. Auf GitHub angemeldet den Link zum Bau öffnen und unten bei „Artifacts“ auf **FilmCraft-iPad** klicken.
2. Die heruntergeladene ZIP-Datei entpacken. Darin liegt `FilmCraft.ipa`.

## 2. PC vorbereiten (nur einmal)

1. **iTunes** und **iCloud** für Windows von der Apple-Webseite installieren, nicht aus dem Microsoft Store.
   Ist schon eine Fassung aus dem Microsoft Store da, vorher deinstallieren.
2. **Sideloadly** von `https://sideloadly.io` installieren. Andere Adressen wie `sideloadly.org` sind nicht vom Hersteller.

## 3. Installieren

1. iPad per USB anschließen, entsperren und „Diesem Computer vertrauen“ bestätigen.
2. Sideloadly öffnen, oben das iPad auswählen und `FilmCraft.ipa` in das Fenster ziehen.
3. Deine Apple-ID eintragen und auf **Start** klicken. Passwort und Bestätigungscode nur in Sideloadly eingeben, nirgends sonst.
4. Warten, bis unten „Done“ steht.

Sideloadly ist ein kostenloses Programm eines anderen Anbieters und meldet sich mit deiner Apple-ID bei Apple an.
Wenn dir das lieber ist, nimm dafür eine eigene, neu angelegte Apple-ID.

## 4. Auf dem iPad freigeben (nur einmal)

1. Einstellungen > Allgemein > VPN und Geräteverwaltung > deine Apple-ID > **Vertrauen**.
2. Einstellungen > Datenschutz und Sicherheit > ganz unten **Entwicklermodus** einschalten.
   Das iPad startet neu; danach noch einmal bestätigen.
   Der Schalter erscheint erst, nachdem die App installiert ist.
3. FilmCraft öffnen.

## Alle 7 Tage erneuern

Mit einer kostenlosen Apple-ID läuft die App 7 Tage, danach öffnet sie sich nicht mehr.
Projekte und Clips bleiben erhalten.

- **Von Hand:** Schritt 3 mit derselben Apple-ID wiederholen, ohne FilmCraft vorher zu löschen.
- **Automatisch:** In Sideloadly beim Installieren die automatische Erneuerung einschalten. Der PC muss dann ab und zu
  laufen und das iPad per USB oder im selben WLAN erreichen.

**FilmCraft nicht vom iPad löschen**, solange du Projekte darin hast: Damit werden auch sie gelöscht.
Vorher in „Dateien“ unter „Auf meinem iPad > FilmCraft“ sichern.

## Projekte vom Windows-PC

1. Die `.fcproj` und die Clips aufs iPad bringen, zum Beispiel über iCloud Drive oder einen USB-Stick.
2. Clips in „Dateien“ nach „Auf meinem iPad > FilmCraft > Medien“ kopieren.
3. In FilmCraft „Open Project…“ wählen und die `.fcproj` öffnen.
4. Findet FilmCraft Clips nicht, erscheint das Fenster „Link Media“. Dort den Ordner durchsuchen lassen:
   FilmCraft sucht dann im eigenen Ordner samt `Medien` nach Dateien mit demselben Namen.

## Wenn etwas nicht geht

Bitte ein Foto der Meldung machen. Stürzt FilmCraft ab, hilft die Datei unter
Einstellungen > Datenschutz und Sicherheit > Analyse und Verbesserungen > Analysedaten, deren Name mit `filmcraft` beginnt.
