"""Visi Sniego testai: python tests/paleisti_testus.py [kelias/iki/Sniegas.pyw] [--dumai] [--gijos N] [--zurnalas byla.txt]

Kiekvienas *_testas.py paleidžiamas atskiru procesu su programos byla (numatytai – ../Sniegas.pyw) ir parašo,
kiek patikrinimų praėjo. Windows API pakeičiamas netikru (unittest.mock), todėl testai veikia ir ne Windows.
ivedimo_testas.py reikia tikro tkinter lango (Linux – Xvfb, pvz. DISPLAY=:99).
--dumai – dar dūmų bandymai (dumu/paleisti.py): visa programa su netikru Windows API, atsitiktiniai veiksmai (3 sėklos,
viena – su netikru ekrano ritmu), būsenų invariantai ir šuoliai, dalinio perpiešimo tikslumas taškas į tašką (reikia
Pillow) ir sluoksnių uždengimas (niekas nesimato pro kelio sniegą).
13.53 (iš „Gemini“ testų): --gijos N – *_testas.py po N lygiagrečiai (numatyta 1: tame pačiame Xvfb lygiagretūs Tk
testai vienas kitam trukdė – slankiklių, gumulų patikros krisdavo); --zurnalas byla.txt – visa išvestis ir į UTF-8 bylą;
vaikiniai procesai rašo UTF-8 (Windows konsolėje lietuviškos raidės nebesugadina išvesties)."""
import os, subprocess, sys, glob, threading, time
from concurrent.futures import ThreadPoolExecutor

cia = os.path.dirname(os.path.abspath(__file__))
try:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except (AttributeError, ValueError):
    pass
argai, gijos, zurnalas, i = [], 1, None, 1
while i < len(sys.argv):
    x = sys.argv[i]
    if x in ("--gijos", "--zurnalas") and i + 1 < len(sys.argv):
        if x == "--gijos":
            gijos = max(1, int(sys.argv[i + 1]))
        else:
            zurnalas = open(sys.argv[i + 1], "w", encoding="utf-8")
        i += 2
        continue
    if x.startswith("--gijos="):
        gijos = max(1, int(x.split("=", 1)[1]))
    elif x.startswith("--zurnalas="):
        zurnalas = open(x.split("=", 1)[1], "w", encoding="utf-8")
    elif not x.startswith("--"):
        argai.append(x)
    i += 1
byla = os.path.abspath(argai[0] if argai else os.path.join(cia, "..", "Sniegas.pyw"))
UTF = dict(os.environ, PYTHONIOENCODING="utf-8")
_uzr = threading.Lock()
_print = print


def print(*a, **k):  # noqa: A001 – ir į žurnalą
    with _uzr:
        _print(*a, **k, flush=True)
        if zurnalas:
            _print(*a, **k, file=zurnalas, flush=True)


def vykdyti_viena(t):
    t0 = time.monotonic()
    r = subprocess.run([sys.executable, t, byla], capture_output=True, text=True, encoding="utf-8", errors="replace",
                       timeout=300, env=UTF)
    paskutine = (r.stdout.strip().splitlines() or ["(nieko)"])[-1]
    gerai = r.returncode == 0 and "/" in paskutine and paskutine.split("/")[0] == paskutine.split("/")[1]
    tekstas = f"{'OK    ' if gerai else 'KLAIDA'} {os.path.basename(t):32} {paskutine}" + \
        (f"  ({time.monotonic() - t0:.0f} s)" if gijos > 1 else "")
    if not gerai:  # pirmiausia – kurios patikros krito (ilgame išvedime jos nukirsdavo)
        tekstas += "\n" + "\n".join(e[:300] for e in r.stdout.splitlines() if "KLAIDA" in e)[:3000]
        tekstas += "\n" + (r.stdout + r.stderr)[-2000:]
    return gerai, tekstas


testai = sorted(glob.glob(os.path.join(cia, "*_testas.py")))
blogi = 0
if gijos > 1:
    with ThreadPoolExecutor(gijos) as ex:
        rez = list(ex.map(vykdyti_viena, testai))
    for gerai, tekstas in rez:
        blogi += not gerai
        print(tekstas)
else:
    for t in testai:
        gerai, tekstas = vykdyti_viena(t)
        blogi += not gerai
        print(tekstas)
if "--dumai" in sys.argv:
    def dumas(pav, env_, tikrinti, laikas=400):
        global blogi
        env = dict(os.environ, KADRU="6000", DAZNIS="0.2", FH=str(laikas - 30), **env_)
        env["PYTHONIOENCODING"] = "utf-8"
        r = subprocess.run([sys.executable, "-u", os.path.join(cia, "dumu", "paleisti.py"), byla], capture_output=True,
                           text=True, encoding="utf-8", errors="replace", timeout=laikas, env=env)
        eil = [e for e in r.stdout.splitlines() if e.startswith(("BAIGTA", "---"))]
        klaida = tikrinti(r.stdout) if r.returncode == 0 else "kodas " + str(r.returncode)
        blogi += bool(klaida)
        print(f"{'KLAIDA' if klaida else 'OK    '} {pav}: {klaida or ''}{eil[-1] if eil else r.stderr[-500:]}")
        if klaida:
            print("\n".join(e for e in r.stdout.splitlines() if e.startswith("---"))[-3000:])

    def baigta_be_klaidu(out):
        return None if any(e.startswith("BAIGTA") and "klaidų=0" in e for e in out.splitlines()) else "klaidų ≠ 0; "

    # 3 – su netikru ekrano ritmu (VSync kadrų planavimas), 4 – su būsenų invariantų ir šuolių sekikliu
    for sekla, extra in ((1, {}), (2, {}), (3, {"RITMAS": "60"})):
        dumas(f"dūmų bandymas, sėkla {sekla}{' (ritmas 60 Hz)' if extra else ''}", dict(SEKLA=str(sekla), **extra),
              baigta_be_klaidu)
    dumas("invariantai ir šuoliai, sėkla 4 (ritmas 120 Hz)", dict(SEKLA="4", GYVAS="1", RITMAS="120",
          SCENARIJUS=os.path.join(cia, "dumu", "invariantai.py")),
          lambda out: baigta_be_klaidu(out) or (None if "INVARIANTAI: {}" in out and "ŠUOLIAI: {}" in out
                                                else "pažeisti invariantai / šuoliai; "), laikas=500)
    try:
        import PIL  # noqa: F401 – pikselių palyginimui
        dumas("dalinis statinio perpiešimas = pilnas (taškas į tašką)",
              dict(SEK="40", SCENARIJUS=os.path.join(cia, "dumu", "pikseliai.py")),
              lambda out: None if "skirtingų taškų: 0" in out else "skiriasi taškai; ", laikas=600)
    except ImportError:
        print("PRALEISTA dalinio perpiešimo patikra – nėra Pillow (pip install pillow)")
    dumas("niekas nesimato pro kelio sniegą (sluoksniai)", dict(SEK="30", SCENARIJUS=os.path.join(cia, "dumu", "dengimas.py")),
          lambda out: None if "visame kelyje: 0 " in out and "po kelio sniegu: 0 " in out else "matosi pro kelią; ",
          laikas=600)
print("Viskas gerai." if not blogi else f"Nepavyko: {blogi}.")
sys.exit(1 if blogi else 0)
