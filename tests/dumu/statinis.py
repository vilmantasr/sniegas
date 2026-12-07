# Žemės sniego (statinio sluoksnio) perpiešimo kaina per kadrą: SCENARIJUS=tests/dumu/statinis.py paleisti.py x.pyw
import time as _t
laikas = [time.perf_counter()]
sn.time.perf_counter = lambda: laikas[0]
a.kadras = lambda: None
random.seed(5)
nn = dict(sn.numatytieji()); nn.update(sniego_senis=False, valytuvai=False, bumbulai=False, fejerverkai=False, egles=True, max_aukstis=40, vejo_kryptis="desine")
a.taikyti_nustatymus(nn); a.langai_judejo = True
a.vejo_zingsnis = lambda dt: setattr(a, "vejas", 4.0)
for i in range(30*40):
    laikas[0] += 1/30; a._kadras()
    if i % 30 == 0: root.update()
kv = {"r": 0, "p": 0}
G = sn.GdiPiesejas
o_r, o_p = G.staciakampis, G.poligonas
def r(self, *x): kv["r"] += 1; return o_r(self, *x)
def p(self, *x): kv["p"] += 1; return o_p(self, *x)
G.staciakampis, G.poligonas = r, p
o_ps = a.perpiesti_statini
laikai = []
def ps(sritis):
    t0 = (_t.perf_counter_ns()/1e9); kv["r"] = kv["p"] = 0; rez = o_ps(sritis)
    laikai.append((((_t.perf_counter_ns()/1e9)-t0)*1000, kv["r"], kv["p"], sritis)); return rez
a.perpiesti_statini = ps
per_kadra = []
for i in range(30*10):
    n0 = len(laikai); laikas[0] += 1/30; a._kadras(); per_kadra.append((sum(x[0] for x in laikai[n0:]), sum(x[1] for x in laikai[n0:]), sum(x[3][2]-x[3][0] for x in laikai[n0:])))
laikai.sort(key=lambda x: -x[0])
print("perpiešimų", len(laikai), "vėjas", round(a.vejas, 1))
for l in laikai[:4]: print(f"  {l[0]:.2f} ms  FillRect {l[1]}  Polygon {l[2]}  sritis {l[3]}")
import statistics; print("mediana", round(statistics.median(x[0] for x in laikai), 2), "ms")
import collections
pl = [x for x in laikai if x[3][2]-x[3][0] > 600]
print("plačių (>600 px) perpiešimų:", len(pl), "per 10 s; vid", round(sum(x[0] for x in pl)/max(1,len(pl)),2), "ms; FillRect vid", round(sum(x[1] for x in pl)/max(1,len(pl))))

per_kadra.sort(reverse=True)
print('kadrai su daugiausia statinio:', [(round(a_,2), r_, w_) for a_, r_, w_ in per_kadra[:6]])
print('kadrų su statiniu > 1 ms:', sum(1 for x in per_kadra if x[0] > 1), 'iš', len(per_kadra))
