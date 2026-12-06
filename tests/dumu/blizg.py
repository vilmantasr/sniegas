"""13.38: apačios kibirkštėlė užgęsta, kai ją užstumia valytuvo krūva ar nuvalomas sniegas po ja."""
from tkinter import messagebox
for nm in ("showinfo", "showerror", "showwarning"): setattr(messagebox, nm, lambda *a_, **k: None)
messagebox.askyesno = lambda *a_, **k: True
laikas = [time.perf_counter()]
sn.time.perf_counter = lambda: laikas[0]
a.kadras = lambda: None
REZ = []
def tikrinti(pav, sal, info=""):
    REZ.append(bool(sal)); print(("  OK  " if sal else "  KLAIDA ") + pav + (f"  [{info}]" if info else ""), flush=True)
def eiti(sek):
    for i in range(int(sek * 30)):
        laikas[0] += 1 / 30; a._kadras()
        if i % 10 == 0: root.update()
nn = dict(sn.numatytieji()); nn.update(sniego_senis=False, valytuvai=False, bumbulai=False, egles=False,
                                       girliandos=False, fejerverkai=False, sniegas_blizga=True)
a.taikyti_nustatymus(nn); a.langai_judejo = True
eiti(2)
base, h = a.pagrindas, a.aukstis
c = next(i for i in range(len(base) // 3, len(base)) if base[i] is not None)
S = sn.STULPELIS
for cc in range(c - 2, c + 3): h[cc] = 20.0
kel = a.kelias
for cc in range(c - 2, c + 3): kel[cc] = 5.0
def kib():
    a.blizgesiai = [{"x": c * S + S / 2, "y": base[c] - 18, "t": 0.0, "trukme": 5.0, "snaige": None, "sena": None,
                     "ledas": None, "langas": None, "zeme_kel": 5.0, "spalva": None}]
n0 = sn.BLIZG_MAKS; sn.BLIZG_MAKS = 1
kib(); a.blizgesiu_zingsnis(0.01)
tikrinti("kibirkštėlė ant pusnies lieka, kol nieko priešais", len(a.blizgesiai) == 1)
kel[c] = 12.0; a.blizgesiu_zingsnis(0.01)
tikrinti("krūva pakilo, bet kibirkštėlė virš jos – lieka", len(a.blizgesiai) == 1)
kel[c] = 19.0; a.blizgesiu_zingsnis(0.01)
tikrinti("krūva uždengė – užgęsta", not a.blizgesiai)
kel[c] = 5.0; kib(); h[c] = 10.0; a.blizgesiu_zingsnis(0.01)
tikrinti("sniegas po ja nuvalytas – užgęsta", not a.blizgesiai)
sn.BLIZG_MAKS = n0
print(f"{sum(REZ)}/{len(REZ)}")
if not all(REZ): sys.exit(1)
