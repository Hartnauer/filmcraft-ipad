#!/usr/bin/env bash
# Baut FilmCraft als echte iPad-App (ohne Browser). Braucht einen Mac mit Xcode und Rust,
# zum Beispiel einen macOS-Rechner von GitHub Actions (siehe .github/workflows/ipad-app.yml).
#   bash nativ/build-nativ.sh          -> FilmCraft.ipa für das iPad, nicht signiert
#   bash nativ/build-nativ.sh --sim    -> FilmCraft.app für den iPad-Simulator
set -euo pipefail
HERE=$(cd "$(dirname "$0")" && pwd)
BASE=c4e987c11c3b06e9f2d337421b6697ce7bb081d0
SRC=${SRC:-$PWD/filmcraft-quelle}
OUT=${OUT:-$PWD/ausgabe}
if [ "${1:-}" = "--sim" ]; then TARGET=aarch64-apple-ios-sim PLATFORM=iPhoneSimulator; else TARGET=aarch64-apple-ios PLATFORM=iPhoneOS; fi
export IPHONEOS_DEPLOYMENT_TARGET=17.0
export CARGO_PROFILE_RELEASE_CODEGEN_UNITS=16
# Der Simulator dient nur zum Testen: schneller übersetzen statt schneller laufen
if [ "${1:-}" = "--sim" ]; then export CARGO_PROFILE_RELEASE_LTO=off; fi

# 1. FilmCraft in genau der Fassung holen, zu der der Patch passt. Nur Dateien mit anderem Inhalt
#    kommen in den Bauordner: so übersetzt cargo beim nächsten Mal nur, was sich geändert hat.
NEU=$(mktemp -d)
git init -q "$NEU"
git -C "$NEU" fetch -q --depth 1 https://github.com/storytold/filmcraft.git "$BASE"
git -C "$NEU" checkout -q FETCH_HEAD
git -C "$NEU" apply "$HERE/filmcraft-nativ.patch"
mkdir -p "$SRC"
rsync -rc --links --perms --delete --exclude=/target --exclude=/.git "$NEU/" "$SRC/"
rm -rf "$NEU"

# 2. Übersetzen
rustup target add "$TARGET"
(cd "$SRC" && cargo build --locked --release --target "$TARGET" -p filmcraft)

# 3. App-Ordner
APP="$OUT/$PLATFORM/FilmCraft.app"
rm -rf "$APP" && mkdir -p "$APP"
cp "$SRC/target/$TARGET/release/filmcraft" "$APP/filmcraft"
VERSION=$(sed -n 's/^version = "\([0-9.]*\)"$/\1/p' "$SRC/Cargo.toml" | head -1)
sed -e "s/__VERSION__/${VERSION:-1.0}/" -e "s/__BUILD__/${GITHUB_RUN_NUMBER:-1}/" -e "s/__PLATFORM__/$PLATFORM/" "$SRC/ipad/native/app/Info.plist" > "$APP/Info.plist"
plutil -lint "$APP/Info.plist"
ICON=$HERE/../icon-512.png
[ -f "$ICON" ] || ICON=$HERE/../ipad/icons/icon-512.png
sips -s format png -z 76 76 "$ICON" --out "$APP/AppIcon76x76~ipad.png" >/dev/null
sips -s format png -z 152 152 "$ICON" --out "$APP/AppIcon76x76@2x~ipad.png" >/dev/null
sips -s format png -z 167 167 "$ICON" --out "$APP/AppIcon83.5x83.5@2x~ipad.png" >/dev/null
cp "$HERE/../LICENSE-MIT" "$HERE/../LICENSE-APACHE" "$HERE/../NOTICE" "$APP/"
printf 'APPL????' > "$APP/PkgInfo"
# Vorläufig signiert; die richtige Signatur setzt das Installationsprogramm mit deiner Apple-ID.
codesign --force --sign - "$APP"

# 4. Installationsdatei
if [ "$PLATFORM" = iPhoneOS ]; then
  TMP=$(mktemp -d) && mkdir "$TMP/Payload" && cp -R "$APP" "$TMP/Payload/"
  rm -f "$OUT/FilmCraft.ipa" && (cd "$TMP" && zip -qry "$OUT/FilmCraft.ipa" Payload)
  ls -lh "$OUT/FilmCraft.ipa"
fi
