# FilmCraft als echte iPad-App (ohne Browser)

Stand: Der Code ist für iPadOS geprüft, der erste Bau läuft gerade.
Gebaut und getestet wird auf einem Mac bei GitHub, siehe unten.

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
- `sim-test.py`: startet die App im iPad-Simulator, importiert Clips und spielt sie ab
- Gebaut wird im öffentlichen Repository `filmcraft-ipad` über `.github/workflows/ipad-app.yml`
