"""14.15: sluoksnių sąveika – glotnios snaigės (AlfaSniegas) + fejerverkai + eglės / pusnys / girliandos.
Tolimų glotnių snaigių kaukė statiniuose plotuose (eglės, pusnys, langų sniegas) turi būti imama iš statinio
sluoksnio (sdc), ne iš perdangos (fdc): perdangoje jau nupiešti fejerverkai, ir jų kibirkštys tuščiose stačiakampių
vietose iškirsdavo skyles glotniose snaigėse (fejerverkas „išlįsdavo“ priešais snaiges)."""
from tkinter import messagebox
for nm in ("showinfo", "showerror", "showwarning"):
    setattr(messagebox, nm, lambda *a_, **k: None)

ZK = []
sn.ZURNALAS.rasyti = lambda t, visada=False: ZK.append(t) if (t.startswith("KLAIDA") or "Traceback" in t or "IŠJUNGTAS" in t) else None
laikas = [time.perf_counter()]
sn.time.perf_counter = lambda: laikas[0]
a.kadras = lambda: None
REZ = []
def tikrinti(pav, sal, info=""):
    REZ.append(bool(sal))
    print(("  OK  " if sal else "  KLAIDA ") + pav + (f"  [{info}]" if info else ""), flush=True)

def eiti(kiek):
    for i in range(kiek):
        laikas[0] += 1 / 30
        a._kadras()
        if i % 15 == 0:
            root.update()

random.seed(7)
nn = dict(sn.numatytieji())
nn.update(sniego_senis=True, valytuvai=True, bumbulai=True, fejerverkai=True, egles=True, girliandos=True,
          snaiges=True, snaiges_glotnios=True, glotniu_astrumas=60, kiekis=600, sniegas_blizga=True)
a.taikyti_nustatymus(nn)

kliutys = {}
o_kl = a.alfa_kliutys
stat_pl = [None]
def kl(toli):
    r = o_kl(toli)
    kliutys[toli] = r
    if not toli and r[1]:  # 14.16: artimų snaigių kryželių buvo (skaičiuojama čia, ne kaukėje)
        kryz[0] += 1
    if toli:
        stat_pl[0] = {tuple(q[:4]) for q in a.statiniai_plotai(su_girliandomis=False)}
    return r
a.alfa_kliutys = kl
kv, fj, kryz = [], [], [0]
o_kauke = a.alfa.kauke
def kauke(fdc, r, saltinis=None):
    kv.append((r, saltinis, kliutys.get(True), stat_pl[0], kliutys.get(False)))
    fj.append(sum(len(g.dalys) for g in a.fj.grupes) if hasattr(a.fj, "grupes") else 0)
    return o_kauke(fdc, r, saltinis)
a.alfa.kauke = kauke
eiti(30)
a.paleisti_fejerverkus()
eiti(240)

stat = [(r, s) for r, s, _, _, _ in kv if s is not None and s[0] == a.sdc]
tikrinti("statiniuose plotuose kaukė imama iš statinio sluoksnio (sdc)", len(stat) > 0, len(stat))

def viduje(r, k):
    return k[0] <= r[0] and k[1] <= r[1] and r[2] <= k[2] and r[3] <= k[3]

blogi = []
for r, s, kl_, st_, _ in kv:
    if s is not None or kl_ is None:
        continue
    girl, sar = kl_
    dinam = [k for k in sar if tuple(k[:4]) not in st_] + [g for g, s_ in girl if s_ is None]
    if any(viduje(r, k) for k in st_) and not any(viduje(r, k) for k in dinam):
        blogi.append(r)
tikrinti("iš perdangos (su fejerverkais) kerpama tik judančių daiktų vietose, ne eglių / pusnių plotuose",
         not blogi, (len(blogi), blogi[:3]))
# 14.16: artimų snaigių blizgesio kryželiai ištisai užpildyti – snaigė ten išvaloma tiesiai, be kaukės (perdangos su
# fejerverkais neskaitoma)
kr_kv = [r for r, s, _, _, kl2 in kv if s is None and kl2 and any(len(k) > 4 and viduje(r, k) for k in kl2[1])]
kl2 = a.alfa_kliutys(False)[1]
tikrinti("artimų snaigių kryželiai – be kaukės iš perdangos, pažymėti kaip ištisai užpildyti",
         kryz[0] > 0 and not kr_kv and all(len(k) == 5 and k[4] == 2 for k in kl2), (kryz[0], len(kr_kv), kl2[:2]))
tikrinti("fejerverkai tikrai piešėsi (kibirkščių buvo)", max(fj, default=0) > 0, max(fj, default=0))
tikrinti("jokių programos, Tk ar blogų GDI/AlphaBlend klaidų", not ZK and not KLAIDOS and not BLOGI,
         (ZK[:1], KLAIDOS[:1], list(BLOGI)[:3]))
print(f"{sum(REZ)}/{len(REZ)}")
root.destroy()
