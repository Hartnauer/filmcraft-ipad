# FilmCraft auf dem iPad

Das ist FilmCraft (derselbe Editor wie auf deinem Windows-PC) als App für den iPad-Home-Bildschirm.
Sie öffnet und speichert dieselben `.fcproj`-Projektdateien wie die Windows-Version.

**Wie es funktioniert:** FilmCraft ist in Rust geschrieben und lässt sich zu WebAssembly kompilieren.
Safari auf dem iPad führt das direkt aus, ohne Mac, Xcode oder App Store. Nach dem ersten Öffnen wird
die App auf dem iPad gespeichert und läuft danach **komplett offline**. Videos und Projekte werden nie
hochgeladen, sie bleiben auf dem iPad.

Geeignete iPads von 2020: iPad (8. Generation), iPad Air (4. Generation) und iPad Pro (2020).
Installiere vorher das neueste iPadOS. Ab iPadOS 26 kann Safari die Grafikkarte über WebGPU nutzen.
Mit älteren Versionen berechnet die App die Vorschau auf dem Prozessor (WebGL2), und die läuft
dann langsamer.

## Inhalt dieses Ordners

| Datei | Wofür |
|---|---|
| `FilmCraft-iPad.zip` | Die fertige App (27 MB). Diese Datei brauchst du. |
| `ANLEITUNG.md` | Diese Anleitung |
| `filmcraft-ipad.patch` | Die Änderungen am FilmCraft-Quellcode für das iPad |
| `build-ipad.sh`, `icons/` | Damit kannst du die App aus einer neueren FilmCraft-Version neu bauen |

## Installation (einmalig, etwa 10 Minuten)

Safari installiert eine App vom Home-Bildschirm nur von einer `https://`-Adresse. Die App-Dateien
müssen deshalb einmal auf einem kostenlosen Webspace liegen. Dort liegt nur das Programm, nie deine
Videos.

### Weg A: Netlify (am einfachsten, am PC)

1. `FilmCraft-iPad.zip` auf dem Windows-PC entpacken (Rechtsklick → „Alle extrahieren…“).
2. Auf https://app.netlify.com ein kostenloses Konto anlegen. Ohne Konto wird die Seite nach kurzer
   Zeit wieder gelöscht.
3. „Add new site“ → „Deploy manually“ und den **entpackten Ordner** in das Browserfenster ziehen.
4. Netlify zeigt eine Adresse wie `https://irgendwas-12345.netlify.app`.

### Weg B: GitHub Pages

1. Ein neues Repository anlegen und den Inhalt des entpackten Ordners hochladen (die Datei
   `filmcraft_web_bg.wasm` ist 62 MB groß und liegt damit unter GitHub's Grenze von 100 MB).
2. Settings → Pages → „Deploy from a branch“ → `main` / `root`.
3. Die Adresse lautet `https://<dein-name>.github.io/<repo>/`.

### Auf dem iPad

1. Die Adresse in **Safari** öffnen und warten, bis FilmCraft erscheint. Beim ersten Mal lädt es
   27 MB.
2. Teilen-Symbol (□↑) → **„Zum Home-Bildschirm“** → „Hinzufügen“.
3. Ab jetzt FilmCraft über das Eulen-Symbol starten. Es läuft im Vollbild und ohne Internet.

## Benutzung

**Bilder und Videos aus der Fotos-App:** Tippe unten rechts auf **„＋ Fotos“**. iPadOS zeigt die
Fotomediathek (und auf Wunsch die Kamera), und du kannst mehrere Bilder und Videos auf einmal
wählen. Sie landen im geöffneten Ordner des Project-Panels. Bietet der Fotos-Dialog oben
„Optionen“ an, wähle dort „Aktuell“: Dann bekommt FilmCraft das Original statt einer
komprimierten Kopie.

FilmCraft startet auf dem iPad mit einem leeren Projekt. Das Demo-Projekt kannst du über
„Open Demo Project“ trotzdem öffnen.

**Windows-Projekt öffnen:**
1. Die `.fcproj`-Datei und die Videos aufs iPad bringen, z. B. über iCloud Drive, OneDrive, einen
   USB-Stick am iPad oder AirDrop.
2. In FilmCraft: **File ▸ Open…** und die `.fcproj` wählen.
3. Die Videos sind zuerst „Media missing“, weil das Projekt auf Windows-Pfade wie
   `C:\Users\…\clip.mp4` zeigt. Wähle **File ▸ Import…** und markiere alle zugehörigen Videos.
   Die iPad-Version verknüpft jede Datei, deren Name zu einem fehlenden Clip passt, **automatisch**
   und legt keine doppelten Clips an. Unten erscheint dann „Linked N offline clip(s)…“.
4. Was übrig bleibt, verknüpfst du im Dialog **Link Media** mit **Locate…**.

**Speichern und Exportieren:** Bei Save, Save As oder einem Export erscheint unten eine Leiste:
- **„In Dateien sichern…“** öffnet das Teilen-Menü. Dort kannst du „In Dateien sichern“ (iPad,
  iCloud, OneDrive), AirDrop zum PC usw. wählen.
- **„Laden“** legt die Datei in Safaris Downloads-Ordner.

**Zurück auf den PC:** Speichere das Projekt in iCloud oder OneDrive und öffne es auf Windows. Die
Medienpfade zeigen dann auf `/files/…`. Verknüpfe sie in FilmCraft auf Windows einmal mit
**File ▸ Link Media…** (Locate oder einen Ordner durchsuchen).

**Bedienung:**
- Tippen ersetzt den Klick. Ziehen mit einem Finger funktioniert wie mit der Maus.
- Ein **langer Druck** öffnet das Kontextmenü, wo FilmCraft eins hat.
- Mit Magic Keyboard oder Smart Keyboard (und Trackpad) gehen alle Tastenkürzel (`J`/`K`/`L`, `⌘K`,
  `,` `.` …). Mit einem Trackpad ist die Bedienung am angenehmsten.
- Ist dir die Oberfläche zu klein oder zu groß: In den Einstellungen (Settings) die Option
  „UI Scale“ ändern.

## Was auf dem iPad anders ist (ehrlich)

- **Weniger Speicher:** Die iPad-Version nutzt automatisch kleinere Zwischenspeicher (256 MB für
  Frames, 128 MB für das Lesen von Dateien), damit iPadOS die App nicht beendet. Das Scrubben durch
  lange 4K-Timelines kann deshalb mehr nachladen als am PC.
- **Ein Prozessorkern:** Die Web-Version rechnet alles auf einem Kern. H.264-, HEVC-, VP9- und
  AV1-Videos dekodiert das iPad mit seinem Hardware-Decoder. ProRes, DNxHR und Ähnliches
  dekodiert FilmCraft selbst, und das ist auf dem iPad deutlich langsamer.
- **Fehlt in der Web-Version:** Render-Previews, Proxys erzeugen, Project Manager und Masken-Tracking.
  Diese Befehle zeigen eine Fehlermeldung.
- **Absturzschutz:** Ungespeicherte Änderungen landen alle 5 Sekunden im App-Speicher und kommen beim
  nächsten Start zurück. Importierte Videos (bis 4 GB) kopiert die App dafür im Hintergrund in ihren
  Speicher. Das belegt Platz auf dem iPad.
- **Getestet** habe ich die App in Chromium mit iPad-Bildschirmgröße, iPad-Kennung und Touch-Eingabe:
  Start, Touch auf der Timeline, Öffnen eines Windows-`.fcproj` mit automatischer Verknüpfung,
  Speichern über die Leiste und der Offline-Start. **Auf einem echten iPad mit Safari ist es noch
  nicht getestet.** Wenn etwas hakt, schick mir die Meldung oder einen Screenshot.

## Problemlösung

- **„FilmCraft stopped working“ / out of memory:** Andere Apps und Safari-Tabs schließen und neu
  starten. Ungespeicherte Änderungen kommen zurück.
- **Schwarze Vorschau oder Grafikfehler:** Die Adresse mit `?webgl` am Ende öffnen, z. B.
  `https://…netlify.app/?webgl`.
- **Sparmodus testweise abschalten** (nur auf iPads mit 6 GB RAM sinnvoll): `?fullmem` anhängen.
- **Neue Version:** Den neuen Ordner auf dieselbe Adresse hochladen und die App einmal mit Internet
  öffnen. Sie aktualisiert sich dann selbst.

## Meldung „FilmCraft wurde beim letzten Mal unerwartet beendet“

- Die Leiste erscheint nur, wenn FilmCraft verschwunden ist, **während es auf dem Bildschirm war**. Safari
  wegwischen oder die App wechseln zählt nicht als Absturz.
- Hinter „Zuletzt:“ stehen die letzten Messwerte vor dem Abbruch. Ein Foto davon hilft bei der Fehlersuche.
- Bricht FilmCraft zweimal kurz nach dem Start ab, öffnet es beim nächsten Mal ein leeres Projekt. Deine Clips
  bleiben gespeichert; „Gesichertes Projekt öffnen“ holt das Projekt zurück.
