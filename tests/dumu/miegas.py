"""13.36: užsnūstančio senio bandymai (miego_testas.py): visa programa su netikru Windows API ir tikru Tk (Xvfb)."""
from tkinter import messagebox
for nm in ("showinfo", "showerror", "showwarning"): setattr(messagebox, nm, lambda *a_, **k: None)
messagebox.askyesno = lambda *a_, **k: True
laikas = [time.perf_counter()]
sn.time.perf_counter = lambda: laikas[0]
a.kadras = lambda: None
REZ = []
def tikrinti(pav, sal, info=""):
    REZ.append(bool(sal)); print(("  OK  " if sal else "  KLAIDA ") + pav + (f"  [{info}]" if info else ""), flush=True)
def nustatyti(**kw):
    nn = dict(sn.numatytieji()); nn.update(sniego_senis=False, valytuvai=False, bumbulai=False, egles=False,
                                           girliandos=False, fejerverkai=False)
    nn.update(kw); a.taikyti_nustatymus(nn); a.langai_judejo = True
def eiti(sek, f=None):
    for i in range(int(sek * 30)):
        laikas[0] += 1 / 30; a._kadras()
        if i % 10 == 0: root.update()
        if f: f(i)
def zai():
    return [d for d in a.valyt_daleles if "z" in d]

print("1. Akys užsnūstant")
T = 30.0
uzm = [sn.senio_miego_akys(t / 10, T) for t in range(0, 300)]
perejimai = sum(1 for x, y in zip(uzm, uzm[1:]) if x != y)
tikrinti("pradžioje atmerktos, 3 lėti mirksniai, tada užmerktos, prieš pabudimą – atmerktos",
         not uzm[0] and perejimai == 8 and uzm[100] and not uzm[-1], perejimai)
ilgiai = [b - a_ for a_, b in sn.SENIO_SNAUDZIA]
tikrinti("mirksniai vis ilgesni, lėtesni už įprastą", ilgiai == sorted(ilgiai) and min(ilgiai) > 4 * sn.SENIO_MIRKSNIS, ilgiai)

print("2. Užsnūdęs senis: užmerktos akys, kyla „z“")
random.seed(5); nustatyti(sniego_senis=True, senio_kiekis=1, senio_stovi=True); eiti(3)
s_ = a.seniai[0]
while s_["busena"] not in sn.SENIO_ANT_PAVIRSIAUS: eiti(0.5)
eiti(0.2)
a.valyt_daleles = []
s_.update(busena="stovi", t=0.0, stoveti=20.0, miega=True)
eiti(1.0)
tikrinti("mirksi užsnūsdamas (t = 1 s – užmerktos)", sn.senio_mirksi(s_) and s_["busena"] == "stovi")
eiti(1.4)
tikrinti("tarp mirksnių atsimerkia (t ≈ 2,4 s – dar užmerktos, 3,1 s – atmerktos)", sn.senio_mirksi(s_))
eiti(0.7)
tikrinti("… atmerktos", not sn.senio_mirksi(s_), round(s_["t"], 2))
tikrinti("kol dar snaudžia – „z“ nėra", not zai())
y_ = []
eiti(5.0, lambda i: y_.append([d["y"] for d in zai()]))
z = zai()
tikrinti("užmigęs: akys užmerktos, būsena „stovi“", sn.senio_mirksi(s_) and s_["busena"] == "stovi")
tikrinti("kyla „z“ (po vieną kas ~1,7 s)", 1 <= len(z) <= 3, len(z))
pirmas = next((l for l in y_ if l), [])
tikrinti("„z“ kyla aukštyn ir didėja (vyresnė – didesnė raidė)", z and z[0]["y"] < pirmas[0] - 20 and (len(z) < 2 or z[0]["z"] >= z[-1]["z"]) and max(d["z"] for d in z) >= 1,
         (pirmas[:1], z[0]["y"] if z else None))
tikrinti("„z“ – virš senio galvos, priekyje", z and z[0]["y"] < s_["y"] - sn.SENIO_H * a.senio_Ps(s_) * 0.4)
SPEC_FR = SPEC["FillRect"]; nupiesta = []
def fr(dc, r, br):
    nupiesta.append(getattr(r, "_obj", r)); return SPEC_FR(dc, r, br)
SPEC["FillRect"] = fr
a.piesti_gumulus([], True, senio=True)
SPEC["FillRect"] = SPEC_FR
tikrinti("„z“ nupiešiama (raidė ir šešėlis)", len(nupiesta) >= 2 * 4 * len(z), (len(nupiesta), len(z)))
po = []; z_atsimerkus = []
def stebeti_po(i):
    po.append((s_["busena"], bool(s_.get("miega"))))
    if s_.get("miega") and not sn.senio_mirksi(s_) and s_["t"] > 10: z_atsimerkus.append(len(zai()))
eiti(13.5, stebeti_po)
tikrinti("prieš pabusdamas atsimerkia, „z“ tuo metu nebėra", z_atsimerkus and not any(z_atsimerkus), z_atsimerkus[:5])
tikrinti("išmiegojęs pabunda ir apsidairo", ("dairosi", False) in po and po[po.index(("dairosi", False)) - 1] == ("stovi", True)
         and not s_.get("miega"), po[-1])
tikrinti("atsimerkus „z“ nebėra (nei kylančių, nei naujų)", not zai(), len(zai()))

print("3. Pataikytas gniūžte – pabunda iškart")
s_.update(busena="stovi", t=0.0, stoveti=40.0, miega=True); eiti(8.0)
s_.update(busena="nukrenta", t=0.0); eiti(0.1)
tikrinti("nebemiega, atsimerkęs, „z“ dingo iškart", not s_.get("miega") and not zai(), len(zai()))
eiti(2.0)
tikrinti("toliau stovi budrus, naujų „z“ nebėra", not s_.get("miega") and not zai(),
         s_["busena"])

print("4. Užsnūsta pats, bet ne per dažnai")
random.seed(11); a.seniai[0]["pabudo"] = laikas[0]
uzmigo = []; budi = [0.0]
def stebeti(i):
    o = a.seniai[0]
    if o.get("miega") and (not uzmigo or uzmigo[-1][1] is not None):
        uzmigo.append([laikas[0], None])
    if not o.get("miega") and uzmigo and uzmigo[-1][1] is None:
        uzmigo[-1][1] = laikas[0]
eiti(600, stebeti)
tikrinti("per 10 min užsnūdo bent kartą", len(uzmigo) >= 1, len(uzmigo))
tarpai = [b[0] - a_[1] for a_, b in zip(uzmigo, uzmigo[1:]) if a_[1] is not None]
tikrinti("tarp miegų – ne mažiau kaip pertrauka", all(t >= sn.SENIO_MIEGO_PERTRAUKA - 0.1 for t in tarpai), [round(t) for t in tarpai])
tikrinti("pirmą kartą – ne anksčiau kaip po pertraukos", not uzmigo or uzmigo[0][0] - (laikas[0] - 600) >= sn.SENIO_MIEGO_PERTRAUKA - 0.1)

print("5. Vaikštantis senis neužsnūsta")
nustatyti(sniego_senis=True, senio_kiekis=2, senio_stovi=False); eiti(3)
for o in a.seniai: o["pabudo"] = -1e9
miego = []
eiti(300, lambda i: miego.extend(o for o in a.seniai if o.get("miega")))
tikrinti("nė vienas neužmigo", not miego, len(miego))

print("6. Knarkia: išpūsdamas „z“ praveria burną")
nustatyti(sniego_senis=True, senio_kiekis=1, senio_stovi=True); eiti(3)
s_ = a.seniai[0]
while s_["busena"] != "stovi": eiti(0.3)
s_.update(t=0.0, stoveti=40.0, miega=True); eiti(sn.SENIO_ZZZ[0] + 0.1)
tikrinti("knarkia ir burna „o“ kitokia nei mirksint", sn.senio_knarkia(s_) and
         set(sn.senio_knarkimo_langeliai("stovi", 0, False)) > set(sn.senio_mirksnio_langeliai("stovi", 0, False)))
eiti(0.6)
tikrinti("tarp „z“ – burna užverta", not sn.senio_knarkia(s_) and sn.senio_mirksi(s_))

print("7. Miegantis nesisveikina; nustatymų keitimas ir „z“")
tikrinti("valytuvui ar žiburėliui nepamoja", not a.senis_gali_sveikintis(s_))
eiti(2.0); n_z = len(zai())
a.naikinti_valytuvus()
tikrinti("pakeitus valytuvus „z“ lieka", n_z > 0 and len(zai()) == n_z, (n_z, len(zai())))
nustatyti(sniego_senis=False); eiti(0.1)
tikrinti("išjungus senius „z“ dingsta", not zai(), len(zai()))

print("8. Pajudinus rankas nubyra sniegas")
nustatyti(sniego_senis=True, senio_kiekis=1, senio_stovi=True, sniegas_ant_senio=True); eiti(3)
s_ = a.seniai[0]
while s_["busena"] != "stovi": eiti(0.3)
for b_, dalis in sn.SENIO_KRATOSI.items():
    s_["sniegas"] = 0.9; n0 = len(a.pustomos)
    s_.update(busena=b_, t=0.0); eiti(0.5)
    krenta = a.pustomos[n0:]
    tikrinti(f"„{b_}“: sniego sumažėjo ~{dalis:.0%}, gabalėliai krenta", abs(s_["sniegas"] - 0.9 * (1 - dalis)) < 0.05
             and krenta, (round(s_["sniegas"], 3), len(krenta)))
s_["sniegas"] = 0.1; n0 = len(a.pustomos); s_.update(busena="rankos", t=0.0); eiti(0.5)
tikrinti("mažai sniego – nenubyra", s_["sniegas"] >= 0.1, (s_["sniegas"], len(a.pustomos) - n0))

print(f"{sum(REZ)}/{len(REZ)}")
root.destroy()
