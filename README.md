# FilmCraft für das iPad

**App öffnen: https://hartnauer.github.io/filmcraft-ipad/**

So kommt FilmCraft auf das iPad:

1. Die Adresse oben in **Safari** öffnen und warten, bis FilmCraft erscheint. Beim ersten Mal lädt es etwa 27 MB.
2. Teilen-Symbol (□↑) → **„Zum Home-Bildschirm“** → „Hinzufügen“.
3. Ab dann FilmCraft über das Symbol starten. Es läuft im Vollbild und auch ohne Internet.

Videos und Projekte bleiben auf dem iPad. Hier liegt nur das Programm.
Bedienung, Windows-Projekte (`.fcproj`) und Grenzen der iPad-Version: siehe [ANLEITUNG.md](ANLEITUNG.md).

## Herkunft und Lizenz

Das ist ein Build von [FilmCraft](https://github.com/storytold/filmcraft) (vom ArtCraft-Team), Stand Commit
`c4e987c11c3b06e9f2d337421b6697ce7bb081d0`, mit Änderungen für das iPad:

- Sparmodus für den Speicher auf Tablets
- Offline-App für den Home-Bildschirm (Manifest, Service Worker)
- automatisches Verknüpfen fehlender Medien über den Dateinamen
- Leiste zum Sichern von Dateien

Die Änderungen stehen vollständig in [`filmcraft-ipad.patch`](filmcraft-ipad.patch). FilmCraft steht unter
MIT oder Apache-2.0 ([`LICENSE-MIT`](LICENSE-MIT), [`LICENSE-APACHE`](LICENSE-APACHE), [`NOTICE`](NOTICE)).
Dieser Build ist inoffiziell und nicht vom FilmCraft- oder ArtCraft-Team.
