"""Visi Sniego testai: python tests/paleisti_testus.py [kelias/iki/Sniegas.pyw] [--dumai]

Kiekvienas *_testas.py paleidžiamas atskiru procesu su programos byla (numatytai – ../Sniegas.pyw) ir parašo,
kiek patikrinimų praėjo. Windows API pakeičiamas netikru (unittest.mock), todėl testai veikia ir ne Windows.
ivedimo_testas.py reikia tikro tkinter lango (Linux – Xvfb, pvz. DISPLAY=:99).
--dumai – dar dūmų bandymai (dumu/paleisti.py): visa programa su netikru Windows API, atsitiktiniai veiksmai (3 sėklos,
viena – su netikru ekrano ritmu), būsenų invariantai ir šuoliai, dalinio perpiešimo tikslumas taškas į tašką (reikia
Pillow) ir sluoksnių uždengimas (niekas nesimato pro kelio sniegą)."""
import os, subprocess, sys, glob

cia = os.path.dirname(os.path.abspath(__file__))
argai = [a for a in sys.argv[1:] if not a.startswith("--")]
byla = os.path.abspath(argai[0] if argai else os.path.join(cia, "..", "Sniegas.pyw"))
blogi = 0
for t in sorted(glob.glob(os.path.join(cia, "*_testas.py"))):
    r = subprocess.run([sys.executable, t, byla], capture_output=True, text=True, timeout=300)
    paskutine = (r.stdout.strip().splitlines() or ["(nieko)"])[-1]
    gerai = r.returncode == 0 and "/" in paskutine and paskutine.split("/")[0] == paskutine.split("/")[1]
    blogi += not gerai
    print(f"{'OK    ' if gerai else 'KLAIDA'} {os.path.basename(t):32} {paskutine}")
    if not gerai:  # pirmiausia – kurios patikros krito (ilgame išvedime jos nukirsdavo)
        print("\n".join(e[:300] for e in r.stdout.splitlines() if "KLAIDA" in e)[:3000])
        print((r.stdout + r.stderr)[-2000:])
if "--dumai" in sys.argv:
    def dumas(pav, env_, tikrinti, laikas=400):
        global blogi
        env = dict(os.environ, KADRU="6000", DAZNIS="0.2", FH=str(laikas - 30), **env_)
        r = subprocess.run([sys.executable, "-u", os.path.join(cia, "dumu", "paleisti.py"), byla], capture_output=True,
                           text=True, timeout=laikas, env=env)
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
