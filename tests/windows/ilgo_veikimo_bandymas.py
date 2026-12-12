"""13.86: ilgas veikimas TIKRAME „Windows“ – Sniegas su diagnostika veikia nurodytą laiką (numatyta 2 val.), kaip
įprastai (galima dirbti kompiuteriu); kas 20 min. trumpam atveriamas ir uždaromas nustatymų langas. Pabaigoje
žurnalas patikrinamas irankiai/zurnalo_tikrintuvas.py (GDI / USER nuotėkis, ilgėjantys stabtelėjimai, klaidos).
Paleisti: pythonw ilgo_veikimo_bandymas.py ..\\Sniegas.pyw [minutės]. Ataskaita – šalia, ilgo_veikimo_bandymas.txt."""
import importlib.machinery, importlib.util, json, subprocess, sys, time, traceback
from pathlib import Path

CIA = Path(__file__).resolve().parent
BYLA = Path(sys.argv[1]).resolve()
MIN = float(sys.argv[2]) if len(sys.argv) > 2 else 120
ATASK = CIA / "ilgo_veikimo_bandymas.txt"
ATASK.write_text("", encoding="utf-8")
def rasyti(t):
    with open(ATASK, "a", encoding="utf-8") as f:
        f.write(time.strftime("%H:%M:%S ") + t + "\n")

spec = importlib.util.spec_from_file_location("sn", BYLA, loader=importlib.machinery.SourceFileLoader("sn", str(BYLA)))
sn = importlib.util.module_from_spec(spec); sys.modules["sn"] = sn; spec.loader.exec_module(sn)
log = sn.DIAGNOSTIKOS_BYLA
if log.exists():
    log.rename(log.with_name(f"sniegas_diagnostika_pries_{time.strftime('%Y%m%d_%H%M%S')}.log"))
try:
    d = json.loads(sn.NUSTATYMU_BYLA.read_text(encoding="utf-8-sig")) if sn.NUSTATYMU_BYLA.exists() else {}
except Exception:
    d = {}
d["diagnostika"] = True
sn.NUSTATYMU_BYLA.write_text(json.dumps(d, ensure_ascii=False, indent=2), encoding="utf-8")
import ctypes
ctypes.set_last_error(0)
mutex = sn.kernel32.CreateMutexW(None, False, "Local\\" + sn.PROGRAMOS_ID)
if ctypes.get_last_error() == 183:
    rasyti("NUTRAUKTA: jau veikia kita Sniego kopija – ją reikia išjungti"); sys.exit(2)
sn.nustatyti_dpi()
root = sn.tk.Tk(); root.withdraw()
klaidos = []
root.report_callback_exception = lambda *e: klaidos.append("".join(traceback.format_exception(*e)))
a = sn.Sniegas(root, False)
if a.__dict__.get("vartotojas_paslepe"):
    a.perjungti_rodyma()
sn.ZURNALAS.ijungtas = True; a.n["diagnostika"] = True
rasyti(f"pradžia: Sniegas {sn.VERSIJA}, {MIN:.0f} min., žurnalas {log}")
def langas(i):
    a.rodyti_nustatymus()
    root.after(15000, a.i_dekla)  # kaip „į dėklą“ (uzdaryti_langa galėtų klausti ar baigti)
    rasyti(f"nustatymų langas atvertas ({i})")
for i in range(1, int(MIN // 20) + 1):
    root.after(int(i * 20 * 60000) - 30000, langas, i)
def pabaiga():
    rasyti("pabaiga" + (" – Tk KLAIDOS:\n" + "\n".join(klaidos) if klaidos else ""))
    a.baigti()
root.after(int(MIN * 60000), pabaiga)
root.mainloop()
r = subprocess.run([sys.executable.replace("pythonw", "python"), str(CIA.parent / "irankiai" / "zurnalo_tikrintuvas.py"),
                    str(log), str(BYLA)], capture_output=True, text=True, encoding="utf-8", errors="replace")
rasyti("žurnalo tikrintuvas:\n" + r.stdout + r.stderr)
rasyti("REZULTATAS: " + ("OK" if r.returncode == 0 and not klaidos else "KLAIDA"))
