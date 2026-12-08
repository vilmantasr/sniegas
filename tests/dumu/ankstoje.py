"""13.14–13.20 audito pataisų bandymai (audito4_testas.py): visa programa su netikru Windows API ir tikru Tk (Xvfb)."""
from tkinter import messagebox
import json
for nm in ("showinfo", "showerror", "showwarning"): setattr(messagebox, nm, lambda *a_, **k: None)
messagebox.askyesno = lambda *a_, **k: True
laikas = [time.perf_counter()]
sn.time.perf_counter = lambda: laikas[0]
a.kadras = lambda: None
REZ = []
def tikrinti(pav, sal, info=""):
    REZ.append(bool(sal)); print(("  OK  " if sal else "  KLAIDA ") + pav + (f"  [{info}]" if info else ""), flush=True)
langai = {}
def enum(cb, lp):
    for h_, v in list(langai.items()):
        a.langu_sarasas.append((h_, tuple(v[:4]), v[4]))
    return 1
SPEC["EnumWindows"] = enum
def nustatyti(**kw):
    nn = dict(sn.numatytieji()); nn.update(sniego_senis=False, valytuvai=False, bumbulai=False, egles=False,
                                           girliandos=False, fejerverkai=False)
    nn.update(kw); a.taikyti_nustatymus(nn); a.langai_judejo = True
def eiti(sek, f=None):
    for i in range(int(sek * 30)):
        laikas[0] += 1 / 30; a._kadras()
        if i % 10 == 0: root.update()
        if f: f(i)
def langas(t_):
    return min(a.langai.items(), key=lambda kv: abs(kv[1]["t"] - t_))


random.seed(int(os.environ.get("SEKLA", "1")))
langai.clear(); langai.update({1: [300, 300, 1000, 900, False], 2: [800, 380, 1000 + int(os.environ.get("PLOTIS", "163")), 900, False]})
nustatyti(sniego_senis=True, senio_kiekis=1, senio_dydziai=False); eiti(2)
s_ = a.seniai[0]
st2 = langas(380)
print("Ps", a.senio_Ps(s_), "vw", a.vw, "langai", {h: (v["l"], v["r"], v["t"], v["matomi"]) for h, v in a.langai.items()}, flush=True)
def i_lopa():
    s_.update(x=1000 + int(os.environ.get("PLOTIS", "163")) / 2, y=st2[1]["t"] - 200, vx=0.0, vy=0.0, busena="krenta", t=0.0, pav=None, st=None, y_fiks=None, iseina=False, iskris=None)
for bandymas in range(5):
    i_lopa(); eiti(3)
    ant = s_.get("pav")
    t0 = laikas[0]; liko = None
    while laikas[0] - t0 < 60:
        eiti(1)
        if s_.get("pav") != ant and s_["busena"] != "nukrenta":
            liko = laikas[0] - t0; break
    print(f"bandymas {bandymas}: ant {ant}, paliko po {liko if liko is None else round(liko)} s, būsena {s_['busena']}", flush=True)
print("REZ", sum(REZ), len(REZ))
