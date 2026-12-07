import json, os, random
from tkinter import messagebox
for nm in ("showinfo", "showerror", "showwarning"): setattr(messagebox, nm, lambda *a_, **k: None)
laikas = [time.perf_counter()]
sn.time.perf_counter = lambda: laikas[0]
a.kadras = lambda: None
random.seed(int(os.environ.get("SEKLA", "7")))
nn = dict(sn.numatytieji()); nn.update(sniego_senis=False, valytuvai=False, bumbulai=False, egles=False, girliandos=False, fejerverkai=False)
if os.environ.get("SVYR"): nn.update(svyravimas=int(os.environ["SVYR"]))
if os.environ.get("VEJAS"): nn.update(vejas=int(os.environ["VEJAS"]), gusio_stiprumas=int(os.environ["GUSIS"]))
a.taikyti_nustatymus(nn); a.langai_judejo = True
import math
if os.environ.get("VFIX"):
    _t=[0.0]
    def _vz(dt):
        _t[0]+=dt; a.vejas = -float(os.environ.get("VFIXK","1"))*(3 + 2.5*math.sin(_t[0]*0.5) + 1.2*math.sin(_t[0]*1.7))
    a.vejo_zingsnis = _vz
print("vejas", a.n["vejas"], "gusis", a.n["gusio_stiprumas"], "sukuriai", a.n["gusiai"], "snaigių", len(a.snaiges))
SEK, NUO = float(os.environ.get("SEK", "30")), float(os.environ.get("NUO", "15"))
out = []
for i in range(int(SEK * 30)):
    laikas[0] += 1 / 30; a._kadras()
    if i % 30 == 0: root.update()
    if i / 30 >= NUO:
        out.append({"f": [(round(f[sn.SX], 1), round(f[sn.SY], 1), round(f[sn.SGYLIS], 2), id(f)) for f in a.snaiges],
                    "h": [round(v, 1) for v in a.aukstis], "b": a.pagrindas[0], "vejas": round(a.vejas, 2)})
json.dump({"kadrai": out, "vw": a.vw, "vh": a.vh}, open(os.environ["ISVESTIS"], "w"))
print("BAIGTA")
