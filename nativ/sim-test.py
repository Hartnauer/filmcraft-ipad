#!/usr/bin/env python3
"""Startet FilmCraft im iPad-Simulator, importiert Clips, spielt sie ab und zeigt, was zu sehen ist.

Aufruf auf einem Mac: python3 nativ/sim-test.py ausgabe/iPhoneSimulator/FilmCraft.app clip1.mov clip2.mov
Bildschirmfotos stehen klein und als base64 im Protokoll, damit man sie ohne Download ansehen kann.
"""
import base64, glob, json, os, plistlib, re, secrets, shutil, socket, subprocess, sys, time

APP, CLIPS = sys.argv[1], sys.argv[2:]
BUNDLE, PORT = "local.filmcraft.ipad", 9886


def run(*args, check=True, **kw):
    r = subprocess.run(args, capture_output=True, text=True, **kw)
    if check and r.returncode:
        print("FEHLER", args, r.stdout[-800:], r.stderr[-800:])
    return r.stdout


def shot(name):
    png, jpg = f"{name}.png", f"{name}.jpg"
    run("xcrun", "simctl", "io", DEVICE, "screenshot", png)
    if not os.path.exists(png):
        return
    # Der Simulator liefert das Bild immer im Hochformat, die App läuft hier quer.
    run("sips", "-r", "270", "-Z", "1300", "-s", "format", "jpeg", "-s", "formatOptions", "50", png, "--out", jpg)
    print(f"##BILD {name}")
    data = base64.b64encode(open(jpg, "rb").read()).decode()
    for i in range(0, len(data), 4000):
        print("##B64", data[i : i + 4000])
    print("##ENDE", flush=True)


# So wie das iPad beim Schneiden gehalten wird: quer. Drehen lässt sich der Simulator nicht von hier.
shutil.copytree(APP, "Quer.app", dirs_exist_ok=True)
APP = "Quer.app"
with open(f"{APP}/Info.plist", "rb") as f:
    info = plistlib.load(f)
info["UISupportedInterfaceOrientations~ipad"] = ["UIInterfaceOrientationLandscapeRight"]
with open(f"{APP}/Info.plist", "wb") as f:
    plistlib.dump(info, f)
run("codesign", "--force", "--sign", "-", APP)

listing = run("xcrun", "simctl", "list", "devices", "available")
pads = re.findall(r"^\s+(iPad Pro[^\n]*?) \(([0-9A-F-]{36})\)", listing, re.M)
print("Simulatoren:", [p[0] for p in pads])
DEVICE = pads[0][1]
run("xcrun", "simctl", "boot", DEVICE)
run("xcrun", "simctl", "bootstatus", DEVICE, "-b")
run("xcrun", "simctl", "install", DEVICE, APP)
data = run("xcrun", "simctl", "get_app_container", DEVICE, BUNDLE, "data").strip()
media = os.path.join(data, "Documents", "Medien")
os.makedirs(media, exist_ok=True)
clips = [shutil.copy(c, media) for c in CLIPS]

token = secrets.token_hex(32)  # nur für diesen Lauf
env = dict(os.environ, SIMCTL_CHILD_FILMCRAFT_CONTROL_TOKEN=token, SIMCTL_CHILD_RUST_LOG="info", SIMCTL_CHILD_RUST_BACKTRACE="1")
log = open("app.log", "w")
app = subprocess.Popen(["xcrun", "simctl", "launch", "--console-pty", DEVICE, BUNDLE, "--empty", "--control", str(PORT)], stdout=log, stderr=log, env=env)


def process():
    """Prozessnummer und Speicher in MB. Apps im Simulator sind Prozesse des Macs."""
    for line in run("ps", "-axo", "pid=,rss=,command=").splitlines():
        number, rss, command = line.split(None, 2)
        if command.split(" --")[0].endswith("Quer.app/filmcraft") and "simctl" not in command:
            return int(number), int(rss) // 1024
    return None, 0


def ask(method, quiet=False, wait=90, **params):
    """Eine Verbindung je Frage: FilmCraft trennt nach 30 Sekunden Stille."""
    with socket.create_connection(("127.0.0.1", PORT), timeout=wait) as s:
        f = s.makefile("rw")

        def one(number, name, args):
            f.write(json.dumps({"id": number, "method": name, "params": args}) + "\n")
            f.flush()
            return json.loads(f.readline() or '{"ok": false, "error": "Verbindung zu"}')

        one(1, "auth", {"token": token})
        answer = one(2, method, params)
    if not quiet or not answer.get("ok"):
        shown = json.dumps(answer.get("result", answer.get("error")))[:900]
        print("OK " if answer.get("ok") else "NEIN", method, json.dumps(params)[-200:], shown, flush=True)
    return answer.get("result")


def do(command, **params):
    return ask("engine.execute", command=command, params=params)


def playing():
    seen = ask("ui.inspect", quiet=True) or {}
    p, now = seen.get("playback", {}), process()
    print("läuft:", now[0], "Speicher MB:", now[1], "Abspielkopf:", seen.get("playhead"), "gezeigt:", p.get("shown"), "ausgelassen:", p.get("dropped"), "Ton:", p.get("audioClock"), "Bilder/s Oberfläche:", round(seen.get("fps") or 0), flush=True)


failed = False
project = os.path.join(data, "Documents", "Test.fcproj")
try:
    for _ in range(60):
        time.sleep(1)
        try:
            ask("ui.inspect", quiet=True)
            break
        except OSError:
            continue
    else:
        raise RuntimeError("FilmCraft antwortet nicht")
    time.sleep(3)
    shot("1-start")
    items = (do("file.import", paths=clips) or {}).get("items") or []
    do("file.newSequence", fromItems=[i["id"] if isinstance(i, dict) else i for i in items])
    time.sleep(4)
    shot("2-importiert")
    ask("ui.playback", action="play")
    for i in range(5):
        time.sleep(3)
        playing()
    shot("3-wiedergabe")
    ask("ui.playback", action="stop")
    do("file.saveAs", path=project)
    print("Projekt MB:", os.path.getsize(project) / 1e6, flush=True)
    export = os.path.join(data, "Documents", "Test.mp4")
    job = do("file.exportMedia", path=export, format="h264", range="custom", startSeconds=0, endSeconds=1)
    for _ in range(40):
        time.sleep(2)
        jobs = [j for j in ask("engine.execute", quiet=True, command="jobs.list", params={}) or [] if j["id"] == (job or {}).get("job")]
        if not jobs or jobs[0]["finished"]:
            break
    print("Export:", json.dumps(jobs)[:600], os.path.exists(export) and os.path.getsize(export), flush=True)
    before = process()
    run("xcrun", "simctl", "launch", DEVICE, "com.apple.Preferences")
    time.sleep(10)
    run("xcrun", "simctl", "launch", DEVICE, BUNDLE)
    time.sleep(4)
    print("Hintergrund und zurück: vorher", before, "nachher", process(), flush=True)
    do("file.open", path=project)
    time.sleep(3)
    shot("4-projekt-wieder-offen")
    playing()
    found = [e for e in ask("ui.elements", quiet=True) or [] if e.get("id") == "project.search"]
    print("Suchfelder:", json.dumps(found)[:700], flush=True)
    if found:
        ask("ui.click", id="project.search", fx=0.4, fy=0.5)
        time.sleep(3)
        shot("5-tastatur")
        found = [e for e in ask("ui.elements", quiet=True) or [] if e.get("id") == "project.search"]
        print("Suchfeld mit Tastatur:", json.dumps(found)[:300], flush=True)
        ask("ui.key", key="Escape")
        time.sleep(2)
    ask("ui.menu.invoke", command="file.import", params={})
    time.sleep(3)
    shot("6-import-dialog")
    # Wie auf dem iPad: ohne alles starten.
    run("xcrun", "simctl", "terminate", DEVICE, BUNDLE)
    run("xcrun", "simctl", "launch", DEVICE, BUNDLE)
    time.sleep(12)
    shot("7-normaler-start")
except Exception as e:  # der Bericht unten hilft weiter
    print("ABBRUCH", repr(e))
    failed = True
    shot("abbruch")
print("Prozess am Ende:", process())
failed = failed or not process()[0]
log.flush()
print("---- app.log")
print(open("app.log", errors="replace").read()[-9000:].replace(token, "***"))
for report in sorted(glob.glob(os.path.expanduser("~/Library/Logs/DiagnosticReports/filmcraft*")))[:1]:
    print("----", os.path.basename(report))
    print(open(report, errors="replace").read()[:6000])
sys.exit(failed)
