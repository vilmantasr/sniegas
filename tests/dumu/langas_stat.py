# Langų sniego perpiešimo kaina ir platūs perpiešimai: SCENARIJUS=tests/dumu/langas_stat.py paleisti.py x.pyw
import time as _t
laikas = [time.perf_counter()]
sn.time.perf_counter = lambda: laikas[0]
a.kadras = lambda: None
random.seed(5)
langai = {1: [200, 75, 1734, 1077, False]}
def enum(cb, lp):
    for h_, v in list(langai.items()):
        a.langu_sarasas.append((h_, tuple(v[:4]), v[4]))
    return 1
SPEC["EnumWindows"] = enum
nn = dict(sn.numatytieji()); nn.update(sniego_senis=False, valytuvai=False, bumbulai=False, fejerverkai=False, egles=False)
a.taikyti_nustatymus(nn); a.langai_judejo = True
a.vejo_zingsnis = lambda dt: setattr(a, "vejas", 4.0)
for i in range(30*60):
    laikas[0] += 1/30; a._kadras()
    if i % 30 == 0: root.update()
o_ps = a.perpiesti_statini; laikai = []
def ps(sritis):
    t0 = _t.perf_counter_ns(); r = o_ps(sritis); laikai.append(((_t.perf_counter_ns()-t0)/1e6, sritis[2]-sritis[0])); return r
a.perpiesti_statini = ps
n_l = [0]; o_pl = a.pazymeti_langa
per = []
for i in range(30*10):
    n0 = len(laikai); laikas[0] += 1/30; a._kadras(); per.append(laikai[n0:])
pl = [x for f in per for x in f if x[1] > 1000]
print("langų sniegas:", [round(max(st["h"]), 1) for st in a.langai.values()])
print("plačių (>1000 px) perpiešimų per 10 s:", len(pl), "vid", round(sum(x[0] for x in pl)/max(1,len(pl)), 2), "ms")
print("kadrai su daugiausia statinio:", sorted([round(sum(x[0] for x in f),2) for f in per], reverse=True)[:6])
