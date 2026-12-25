#!/usr/bin/env python3
"""Startet FilmCraft im iPad-Simulator, importiert Clips, spielt sie ab und zeigt, was zu sehen ist.

Aufruf auf einem Mac: python3 nativ/sim-test.py ausgabe/iPhoneSimulator/FilmCraft.app clip1.mov clip2.mov
Bildschirmfotos stehen klein und als base64 im Protokoll, damit man sie ohne Download ansehen kann.
"""
import base64, glob, json, os, re, secrets, shutil, socket, subprocess, sys, time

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
    # Der Simulator liefert das Bild immer im Hochformat.
    run("sips", "-Z", "1100", "-s", "format", "jpeg", "-s", "formatOptions", "45", png, "--out", jpg)
    print(f"##BILD {name}")
    data = base64.b64encode(open(jpg, "rb").read()).decode()
    for i in range(0, len(data), 4000):
        print("##B64", data[i : i + 4000])
    print("##ENDE", flush=True)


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


def pid():
    m = re.search(rf"^(\d+)\s+\S+\s+UIKitApplication:{re.escape(BUNDLE)}", run("xcrun", "simctl", "spawn", DEVICE, "launchctl", "list"), re.M)
    return m and int(m[1])


class Control:
    def __init__(self):
        self.s = socket.create_connection(("127.0.0.1", PORT), timeout=60)
        self.f, self.n = self.s.makefile("rw"), 0
        self.ask("auth", token=token)

    def ask(self, method, **params):
        self.n += 1
        self.f.write(json.dumps({"id": self.n, "method": method, "params": params}) + "\n")
        self.f.flush()
        answer = json.loads(self.f.readline() or '{"ok": false, "error": "Verbindung zu"}')
        shown = "" if method == "auth" else json.dumps(answer.get("result", answer.get("error")))[:700]
        print("OK " if answer.get("ok") else "NEIN", method, json.dumps(params)[:160] if method != "auth" else "", shown, flush=True)
        return answer.get("result")

    def do(self, command, **params):
        return self.ask("engine.execute", command=command, params=params)


failed = False
try:
    for _ in range(60):
        time.sleep(1)
        try:
            control = Control()
            break
        except OSError:
            continue
    else:
        raise RuntimeError("FilmCraft antwortet nicht")
    time.sleep(3)
    shot("1-start")
    control.ask("ui.inspect")
    imported = control.do("file.import", paths=clips) or {}
    items = imported.get("items") or imported.get("imported") or []
    items = [i["id"] if isinstance(i, dict) else i for i in items]
    control.do("file.newSequence", fromItems=items)
    time.sleep(4)
    shot("2-importiert")
    control.ask("ui.playback", action="play")
    for i in range(4):
        time.sleep(5)
        p = pid()
        print("läuft:", p, "Speicher MB:", int(run("ps", "-o", "rss=", "-p", str(p)) or 0) // 1024 if p else "-", flush=True)
    shot("3-wiedergabe")
    control.ask("perf.stats")
    control.ask("ui.playback", action="stop")
    before = pid()
    run("xcrun", "simctl", "launch", DEVICE, "com.apple.Preferences")
    time.sleep(10)
    run("xcrun", "simctl", "launch", DEVICE, BUNDLE)
    time.sleep(5)
    print("Hintergrund und zurück: vorher", before, "nachher", pid(), flush=True)
    shot("4-zurueck")
    control.ask("ui.menu.invoke", command="file.import", params={})
    time.sleep(3)
    shot("5-import-dialog")
except Exception as e:  # der Bericht unten hilft weiter
    print("ABBRUCH", repr(e))
    failed = True
    shot("abbruch")
print("Prozess am Ende:", pid())
failed = failed or not pid()
log.flush()
print("---- app.log")
print(open("app.log", errors="replace").read()[-9000:].replace(token, "***"))
for report in sorted(glob.glob(os.path.expanduser("~/Library/Logs/DiagnosticReports/filmcraft*")))[:1]:
    print("----", os.path.basename(report))
    print(open(report, errors="replace").read()[:6000])
sys.exit(failed)
