# FilmCraft als echte iPad-App (ohne Browser)

Stand: Die App ist gebaut und läuft im iPad-Simulator. Auf einem echten iPad ist sie noch nicht ausprobiert.
Installieren mit einem Windows-PC: siehe `INSTALLIEREN.md`.

Im Simulator geprüft: Import von zwei 4K-Clips (H.264, HEVC HDR), Sequenz anlegen, Abspielen ohne Absturz,
`.fcproj` speichern und wieder öffnen, Export einer Sekunde H.264, App wechseln und zurück.
Nicht prüfbar im Simulator: flüssige Wiedergabe (er hat keinen Hardware-Decoder) und der Speicherbedarf mit vielen Clips.

## Was anders ist als im Browser

- Die ganze Desktop-Fassung läuft auf dem iPad, mit Metal statt WebGL und Apples Hardware-Decoder für Videos.
- Die Speichergrenze von Safari-Seiten gilt nicht mehr; es gilt die höhere Grenze für Apps.
- „Importieren“ fragt: Fotos oder Dateien. Clips werden im Original nach „Auf meinem iPad > FilmCraft > Medien“ kopiert.
- Projekte und Exporte liegen in der App „Dateien“ unter „Auf meinem iPad > FilmCraft“.

## Noch nicht enthalten

- Kopieren und Einfügen zwischen FilmCraft und anderen Apps (innerhalb von FilmCraft geht es).
- `.fcproj` direkt aus „Dateien“ mit FilmCraft öffnen; der Weg geht über „Öffnen“ in FilmCraft.
- Ordner auswählen: Es wird immer der FilmCraft-Ordner genommen.

## Dateien

- `filmcraft-nativ.patch`: alle Änderungen gegenüber storytold/filmcraft c4e987c
- `build-nativ.sh`: baut auf einem Mac die `FilmCraft.ipa`
- `sim-test.py`: probiert die App im iPad-Simulator aus und legt Bilder ins Protokoll
- Gebaut wird im öffentlichen Repository `filmcraft-ipad` über `.github/workflows/ipad-app.yml`: der Simulator-Test bei
  jeder Änderung, die `FilmCraft.ipa` von Hand („Run workflow“) oder mit `[ipad]` in der Commit-Nachricht
