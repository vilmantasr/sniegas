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


print("1. Valytuvo dūmelis ant lango – lango gylyje")
random.seed(1); langai.clear(); langai.update({1: [200, 500, 1600, 900, False]})
nustatyti(valytuvai=True, valytuvu_kiekis=1); eiti(1)
h1, st1 = langas(500)
e = a.valytuvai[0]
e.update(busena="vaziuoja", pav=("langas", h1), st=st1, x=800.0, y=st1["t"], kryptis=1)
a.valyt_daleles.clear(); a.valyt_dumai(e, 2)
tikrinti("dūmelis – „l“ ir „is_lango“ = lango viršus",
         a.valyt_daleles and all(d.get("l") and d.get("is_lango") == st1["t"] for d in a.valyt_daleles),
         [(d.get("l"), d.get("is_lango")) for d in a.valyt_daleles])
tikrinti("dūmelis – to lango gylyje (daleles_t)", all(a.daleles_t(d) == st1["t"] for d in a.valyt_daleles))
e.update(pav=("zeme", 0), st=None, y=a.vh - 10)
a.valyt_daleles.clear(); a.valyt_dumai(e, 2)
tikrinti("ant žemės – be lango žymų", a.valyt_daleles and not any("is_lango" in d or "l" in d for d in a.valyt_daleles))

print("2. Be snaigių valytuvai nevažinėja ant langų")
random.seed(2); langai.clear(); langai.update({1: [200, 400, 1600, 900, False]})
nustatyti(valytuvai=True, valytuvu_kiekis=3, kaupti_languose=True); eiti(1)
tikrinti("sninga – langai yra", any(p[0][0] == "langas" for p in a.valyt_pavirsiai()))
h1, st1 = langas(400)
e = a.valytuvai[0]
e.update(busena="vaziuoja", pav=("langas", h1), st=st1, x=800.0, y=st1["t"])
a.n["snaiges"] = False
tikrinti("be snaigių – langų paviršių nėra", all(p[0][0] == "zeme" for p in a.valyt_pavirsiai()))
tikrinti("be snaigių – valytuvas ant lango paviršiaus nebeturi", a.valyt_pavirsius(e) is None)
a.n["snaiges"] = True

print("3. Pasikeitus ekranams – nustatymų langas persiskaičiuoja")
senas, sena_f = a.monitoriai, sn.gauti_monitorius
a.monitoriai = [((0, 0, 3840, 2160), (0, 0, 3840, 2120))]
a.pritaikyti_lango_dydi(); root.update_idletasks()
tikrinti("didelis ekranas – be slinkties", not a.slinkti_galima)
sn.gauti_monitorius = lambda: [((0, 0, 1280, 720), (0, 0, 1280, 680))]
try:
    a.tikrinti_ekranus(); root.update_idletasks()
finally:
    sn.gauti_monitorius = sena_f
tikrinti("mažas ekranas – atsirado slinktis", a.slinkti_galima)
tikrinti("lango aukštis ≤ darbo sritis", root.winfo_reqheight() + 40 <= 680 + 1, root.winfo_reqheight())
sn.gauti_monitorius = lambda: senas
try:
    a.tikrinti_ekranus()
finally:
    sn.gauti_monitorius = sena_f
eiti(0.5)

print("4. „↶ Atšaukti“: neišverstas pavadinimas, pakartotinis paspaudimas")
nustatyti(egles=True, egliu_kiekis=7)
pries = json.loads(json.dumps(a.n))
a.pritaikyti_paruostuka(1, klausti=False)
tikrinti("įsimintas neišverstas pavadinimas", a.pries_paruostuka[0] == sn.PARUOSTUKAI[1][0], a.pries_paruostuka[0])
tikrinti("paruoštukas galioja", a.aktyvus_paruostukas() == 1)
a.pritaikyti_paruostuka(1, klausti=False)
skir = {k for k in pries if pries[k] != a.pries_paruostuka[1][k]}
tikrinti("antras paspaudimas – savas derinys neperrašytas", not skir, skir)
a.atsaukti_paruostuka(); root.update()
skir = {k for k in pries if pries[k] != a.n[k]}
tikrinti("atšaukus – savas derinys", not skir, skir)
nn = dict(sn.numatytieji()); nn["kalba"] = a.n["kalba"]; a.taikyti_nustatymus(nn); a.pries_paruostuka = None
a.atkurti_numatytuosius(klausti=False)
tikrinti("„Numatytasis“, kai jau numatytieji – neįsimenama", not a.__dict__.get("pries_paruostuka"))
nustatyti(egles=True, egliu_kiekis=7); a.atkurti_numatytuosius(klausti=False)
tikrinti("„Numatytasis“ – įsimintas neišverstas", a.pries_paruostuka[0] == sn.NUMATYTUJU_PAV)
sn.nustatyti_kalba("en")
try:
    tekstas = sn.T("Grąžinti nustatymus, buvusius prieš paskutinį pritaikytą paruoštuką („{p}“).").format(
        p=sn.T(a.pries_paruostuka[0]))
finally:
    sn.nustatyti_kalba(a.n["kalba"])
tikrinti("patarimas angliškai – angliškas pavadinimas", "Default" in tekstas and "Numatytasis" not in tekstas, tekstas)

print("5. atlaisvinti_isteklius be mmcss / alfa – be netikrų klaidų")
tuscias = sn.Sniegas.__new__(sn.Sniegas)
irasai = []; sena_r = sn.ZURNALAS.rasyti
sn.ZURNALAS.rasyti = lambda t, *x, **k: irasai.append(t)
try:
    tuscias.atlaisvinti_isteklius()
finally:
    sn.ZURNALAS.rasyti = sena_r
blogi = [t for t in irasai if "AttributeError" in t]
tikrinti("žurnale nėra netikrų AttributeError", not blogi, [t.strip().splitlines()[-1] for t in blogi])

print("6. Diagnostika matuoja nustatymų lango paspaudimus")
nustatyti(sniego_senis=True, senio_kiekis=1); root.update()
sena_p = a.piesti_senio_perziura
a.piesti_senio_perziura = lambda *x, **k: (laikas.__setitem__(0, laikas[0] + 0.005), sena_p(*x, **k))  # laikas – netikras
buvo = sn.ZURNALAS.ijungtas; sn.ZURNALAS.ijungtas = True
try:
    a._kitu_darbai.clear(); a.valdikliai["senio_pirstines"].invoke()
finally:
    sn.ZURNALAS.ijungtas = buvo; del a.piesti_senio_perziura
tikrinti("užrašyta „nustatymų langas: senio_pirstines“",
         any(p == "nustatymų langas: senio_pirstines" and b - a_ > 0.004 for p, a_, b in a._kitu_darbai), a._kitu_darbai[:3])
a._kitu_darbai.clear(); sn.ZURNALAS.ijungtas = False
a.valdikliai["senio_pirstines"].invoke()
tikrinti("išjungus diagnostiką – nematuojama", not a._kitu_darbai)

print("7. (13.15) Laikmačio darbai neskaičiuojami dukart")
def ilgas_darbas():
    laikas[0] += 0.01
buvo = sn.ZURNALAS.ijungtas; sn.ZURNALAS.ijungtas = True
try:
    a._kitu_darbai.clear(); a.root.after(0, ilgas_darbas); root.update(); root.update()
finally:
    sn.ZURNALAS.ijungtas = buvo
vardai = [p for p, _, _ in a._kitu_darbai]
tikrinti("darbas užrašytas vieną kartą savo vardu", vardai.count("ilgas_darbas") == 1 and not any("callit" in v for v in vardai), vardai)

print("8. (13.15) Senių kadrai piešiami tik prireikus")
langai.clear(); nustatyti(sniego_senis=True, senio_kiekis=2, senio_dydziai=True)
juostos = list(a.senio_juostos.values())
tikrinti("ką tik sukūrus – nė vieno kadro", juostos and all(not j["nupiesti"] for j in juostos))
eiti(3)
tikrinti("rodant – nupiešti tik naudojami", any(j["nupiesti"] for j in juostos)
         and all(len(j["nupiesti"]) < 2 * len(sn.SENIO_KADRAI) for j in juostos), [len(j["nupiesti"]) for j in juostos])
sp = juostos[0]; prieš = len(sp["nupiesti"])
nr = next(k for k in range(2 * len(sn.SENIO_KADRAI)) if k not in sp["nupiesti"])
a.senio_kadras_juostoje(sp, nr); a.senio_kadras_juostoje(sp, nr)
tikrinti("kadras nupiešiamas vieną kartą", nr in sp["nupiesti"] and len(sp["nupiesti"]) == prieš + 1)
a.kint["senio_storas_salikas"].set(not a.n["senio_storas_salikas"]); a.pakeista("senio_storas_salikas")
tikrinti("pakeitus šaliką – naujos juostos, dar tuščios", all(not j["nupiesti"] for j in a.senio_juostos.values())
         and all(j["storas"] == sn.SENIO_SALIKAS_STORAS[0] for j in a.senio_juostos.values()))
eiti(1)

print("9. (13.16) Senės papuošimai: gėlytės ir dažytos lūpos")
P_ = sn.SENIO_PUOSMENOS
tikrinti("naujos puošmenos yra, „plika“ – paskutinė", {"gele", "gele_balta", "dazytos"} <= set(P_) and P_[-1] == "plika")
tikrinti("ne mažiau nei daugiausia senių", len(P_) >= sn.RIBOS["senio_kiekis"][1])
blogi = []
for poza, k in (("stovi", 0), ("kabo", 12), ("dreba", 1), ("ciaudi", 1), ("dairosi", 0), ("eina", 3)):
    a_, b_ = sn.senio_tinklelis(poza, k, False), sn.senio_tinklelis(poza, k, False, 0, 0, "dazytos")
    burna = [(x, y) for y in range(sn.SENIO_H) for x in range(sn.SENIO_W) if a_[y][x] == sn.SENIO_SPALVOS["K"]
             and b_[y][x] == sn.SENIO_SPALVOS["M"]]
    if not burna: blogi.append(poza)
tikrinti("lūpos nudažomos visose pozose", not blogi, blogi)
for p in ("gele", "gele_balta", "dazytos"):
    tikrinti(f"„{p}“ – papuošimo langeliai yra", len(sn.senio_puosmenos_langeliai("stovi", 0, False, p)) > 0)
langai.clear(); nustatyti(sniego_senis=True, senio_kiekis=5); eiti(1)
tikrinti("5 seniai – visi skirtingi papuošimai", len({s_["puosmena"] for s_ in a.seniai}) == 5)
eiti(2)

print("10. (13.18) Subyrėjęs senis iškrenta su kitu papuošimu")
langai.clear(); nustatyti(sniego_senis=True, senio_kiekis=2); eiti(2)
s1, s2 = a.seniai
while s1["busena"] == "nera" or s1["y"] is None: eiti(0.5)
blogi = []
for _ in range(20):
    pries = s1["puosmena"]
    s1["busena"] = "stovi"; a.senio_subyreti(s1, a.senio_Ps(s1))
    if s1["puosmena"] == pries or s1["puosmena"] == s2["puosmena"]: blogi.append((pries, s1["puosmena"], s2["puosmena"]))
tikrinti("kitas papuošimas, nesutampa su kito senio", not blogi, blogi[:3])
eiti(10)
tikrinti("vėl iškrito", s1["busena"] != "nera", s1["busena"])

print("11. (13.19) Atsarginis senio piešimas ir įdėti sąsajos kvietimai")
langai.clear(); nustatyti(sniego_senis=True, senio_kiekis=1); eiti(1)
for j in a.senio_juostos.values(): j["nupiesti"].clear()  # kaip ką tik sukurtos
sena_v = a.senio_vaizdas
a.senio_vaizdas = lambda *x, **k: None  # nepavyko sukurti vaizdo
try:
    eiti(0.5)
finally:
    del a.senio_vaizdas
s1 = a.seniai[0]
tikrinti("atsarginiame kelyje kadras nupieštas juostoje",
         s1["busena"] == "nera" or any(j["nupiesti"] for j in a.senio_juostos.values()), s1["busena"])
buvo = sn.ZURNALAS.ijungtas; sn.ZURNALAS.ijungtas = True
import tkinter as _tk
def vidinis():
    laikas[0] += 0.002
def isorinis():
    a._sasajos_veiksmas = "nustatymų langas: bandymas"
    _tk.CallWrapper(vidinis, None, root)()
    laikas[0] += 0.005
try:
    a._kitu_darbai.clear(); _tk.CallWrapper(isorinis, None, root)()
finally:
    sn.ZURNALAS.ijungtas = buvo
tikrinti("išorinio veiksmo vardas išliko", any(p_ == "nustatymų langas: bandymas" for p_, *_ in a._kitu_darbai),
         [p_ for p_, *_ in a._kitu_darbai])
tikrinti("vidinis užrašytas atskirai", any("vidinis" in p_ for p_, *_ in a._kitu_darbai))
tikrinti("po visko vardas nebeliko", not a.__dict__.get("_sasajos_veiksmas"))

print("12. (13.20) Penktas auditas")
langai.clear(); nustatyti(sniego_senis=True, senio_kiekis=1, bumbulai=True, fejerverkai=True); eiti(0.5)
a.fejerverkai_dabar(); eiti(0.3); a.atnaujinti_fejerverku_valdiklius(); root.update()
tikrinti("šou vyksta – „■ Sustabdyti“", a.fj.aktyvus and a.fj_mygtukas.forma == "sustabdyti", a.fj_mygtukas.forma)
a.perjungti_rodyma(); root.update()
tikrinti("paslėpus – „▶ Paleisti“", not a.fj.aktyvus and a.fj_mygtukas.forma == "paleisti", a.fj_mygtukas.forma)
a.perjungti_rodyma(); eiti(0.2)
nustatyti(bumbulai=True, bumbulai_languose=True, kaupti_languose=True); root.update()
tikrinti("sninga – bumbuliukai ant langų", a.bumbulai_ant_langu())
a.perjungti_sniega(); root.update()
tikrinti("be snaigių – ne ant langų", not a.bumbulai_ant_langu())
tikrinti("„Ir ant langų“ papilkėjo, su ⚠", "disabled" in a.valdikliai["bumbulai_languose"].state()
         and "Snaigės" in (a.papildomi_aprasai["bumbulai_languose"]() or ""))
a.perjungti_sniega(); root.update()
tikrinti("vėl sninga – aktyvu", a.bumbulai_ant_langu() and "disabled" not in a.valdikliai["bumbulai_languose"].state())
p_ = a.senio_perziura
nustatyti(sniego_senis=True, senio_stovi=False); root.update()
p_.update(busena="meta", t=0.0, jega=1.0, taiko=True)
a.n["senio_stovi"] = True; a.senio_perz_sustoti()
tikrinti("peržiūra: metantis įjungus „Tik stovi“ – stovi, veiksmas nutrauktas",
         p_["busena"] == "stovi" and p_.get("jega") is None and not p_.get("taiko"), (p_["busena"], p_.get("jega")))
a.uzvesta.discard("senis"); p_.update(busena="nukrenta", t=0.0)
mirk = []
sena_m = sn.senio_mirksnio_langeliai
sn.senio_mirksnio_langeliai = lambda *x: (mirk.append(1), sena_m(*x))[1]
try:
    a.piesti_senio_perziura()
finally:
    sn.senio_mirksnio_langeliai = sena_m
tikrinti("peržiūra: nukritęs nenuvedus pelės – užsimerkęs", mirk)
langai.update({1: [200, 400, 1600, 900, False]})
nustatyti(valytuvai=True, kaupti_languose=False); eiti(0.5)
tikrinti("tik valytuvai, nekaupiant – langai nesekami", not a.langai, list(a.langai))
nustatyti(sniego_senis=True, kaupti_languose=False); eiti(0.5)
tikrinti("su seniais – sekami", bool(a.langai))
nustatyti(sniego_senis=True, senio_stovi=True, senio_lemputes=False); root.update()
tikrinti("animacijos sąrašas: ⚠ be lempučių", "Lemputės ant šluotos" in (a.papildomi_aprasai["senio_lempuciu_animacija"]() or ""))
a.n["senio_lemputes"] = True
tikrinti("su lemputėmis – be ⚠", a.papildomi_aprasai["senio_lempuciu_animacija"]() is None)
langai.clear(); eiti(0.5)

print(f"{sum(REZ)}/{len(REZ)}")
root.destroy()
