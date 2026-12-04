"""13.13 audito pataisų bandymai (audito3_testas.py): visa programa su netikru Windows API ir tikru Tk (Xvfb)."""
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

print("1. Atsiradimas ore – ekrane, ne už jo viršaus")
random.seed(1); langai.clear(); langai.update({1: [200, 60, 1600, 900, False]})
nustatyti(sniego_senis=True, senio_kiekis=1, valytuvai=True, valytuvu_kiekis=1); eiti(1)
blogi = []
s_ = a.seniai[0]
for _ in range(30):
    a.senio_atsirasti(s_)
    H = sn.SENIO_H * a.senio_Ps(s_)
    if s_["y"] < min(s_["iskris_xy"][1] - 1, H) - 0.01: blogi.append((s_["y"], s_["iskris_xy"]))
tikrinti("senis atsiranda ne aukščiau ekrano viršaus + jo aukščio", not blogi, blogi[:3])
pust = [d for d in a.valyt_daleles if d.get("arti")]
tikrinti("pūstelėjimas – ekrane (y ≥ 0)", pust and min(d["y"] for d in pust) >= 0, min((d["y"] for d in pust), default=None))
e = a.valytuvai[0]
blogi = []
for _ in range(20):
    e.update(busena="nera", tikslas=None); a.valyt_atsirasti(e)
    if e["busena"] == "krenta" and e["y"] < sn.VALYT_AUKSTIS * a.valyt_Pe - 0.01: blogi.append(e["y"])
tikrinti("valytuvas atsiranda ne aukščiau ekrano viršaus", not blogi, blogi[:3])
h1, st1 = langas(60)
tikrinti("atsiradimo_y: 260 px virš tikslo, kai vietos užtenka", abs(a.atsiradimo_y(500, 900, 50) - (900 - 260 * a.k)) < 0.01)

print("2. „letai“ išvaloma nusileidus")
random.seed(2); langai.clear(); langai.update({1: [200, 500, 1600, 900, False]})
nustatyti(valytuvai=True, valytuvu_kiekis=1); eiti(1)
h1, st1 = langas(500)
e = a.valytuvai[0]
e.update(busena="krenta", x=800.0, y=st1["t"] - 20, vy=0.0, pav=None, st=None, letai=0.25)
eiti(0.5)
tikrinti("valytuvas nusileido per < 0,25 s ir letai = None", e["busena"] == "vaziuoja" and not e.get("letai"),
         (e["busena"], e.get("letai")))
nustatyti(sniego_senis=True, senio_kiekis=1, senio_stovi=True); eiti(1)
s_ = a.seniai[0]
h1, st1 = langas(500)
s_.update(busena="krenta", x=800.0, y=st1["t"] - 20, vy=0.0, vx=0.0, pav=None, st=None, iskris=None, letai=0.25)
eiti(0.5)
tikrinti("senis nusileido ir letai = None", s_["busena"] != "krenta" and not s_.get("letai"), (s_["busena"], s_.get("letai")))

print("3. Pūstelėjimo dalelės nedingsta ant lango")
a.valyt_daleles.clear()
d = {"x": 800.0, "y": st1["t"] - 5, "vx": 0.0, "vy": 40.0, "gyv": 1.0, "kiekis": 0.0, "sena": None, "arti": True,
     "spalva": "#ffffff", "dyd": 2}
a.valyt_daleles.append(d)
a.valyt_daleliu_zingsnis(0.2)
tikrinti("„arti“ dalelė pralekia lango viršų ir gyvuoja", d in a.valyt_daleles and d["y"] > st1["t"], d["y"] - st1["t"])

print("4. Be snaigių ant langų ledas nesusidaro")
random.seed(4); langai.clear(); langai.update({1: [200, 500, 1600, 900, False]})
# 13.20: be snaigių langai sekami tik dėl senių (ne dėl valytuvų) – kad langas būtų
nustatyti(snaiges=False, valytuvai=True, valytuvu_kiekis=1, ledas_languose=True, sniego_senis=True, senio_kiekis=1); eiti(1)
h1, st1 = langas(500)
n_ = len(st1["h"]); st1["valyta"] = bytearray(b"\x01" * n_); st1["pliko_laikas"] = [999.0] * n_; st1["apsnigta"] = [0.0] * n_
for _ in range(40):
    a.ledo_t = 1.0; a.ledo_zingsnis(0.01)
tikrinti("be snaigių – ledo nėra (ir žymės išvalytos)", not st1.get("ledas") and "valyta" not in st1)
tikrinti("„Nuvalytos langų vietos apledėja“ papilkėjusi", "disabled" in a.valdikliai["ledas_languose"].state())

print("5. Bumbuliukai skirtinguose paviršiuose nesusiduria")
b1 = {"busena": "rieda", "x": 500.0, "y": 600.0, "r": 10.0, "v": 50.0, "vy": 0.0, "ore": False, "pav": ("zeme", 0), "kryptis": 1}
b2 = {"busena": "rieda", "x": 505.0, "y": 600.0, "r": 10.0, "v": -50.0, "vy": 0.0, "ore": False, "pav": ("langas", 1), "kryptis": -1}
a.bumbulai = [b1, b2]; a.bumbulu_susidurimai()
tikrinti("langas ↔ žemė – nepaveikia", b1["v"] == 50.0 and b2["v"] == -50.0 and b1["x"] == 500.0)
b2["pav"] = ("zeme", 0); a.bumbulu_susidurimai()
tikrinti("tame pačiame paviršiuje – atšoka", b1["v"] < 50.0)
a.bumbulai = []

print("6. Pakeltu verstuvu valytuvas bumbuliuko nestumia")
random.seed(6); langai.clear(); langai.update({1: [200, 500, 1600, 900, False]})
nustatyti(snaiges=True, valytuvai=True, valytuvu_kiekis=1, bumbulai=True, bumbulu_kiekis=1, bumbulu_dingsta=False); eiti(2)
h1, st1 = langas(500)
e = a.valytuvai[0]; b = a.bumbulai[0]
pav = ("langas", h1)
e.update(busena="vaziuoja", pav=pav, st=st1, x=800.0, y=st1["t"], kryptis=1, atgal=0, verstuvas=1.0, pauze=0.0, sveikinasi=None)
verst = 800.0 + a.valyt_pus()
b.update(busena="rieda", pav=pav, st=st1, x=verst + b["r"] * 0.5, y=st1["t"], v=0.0, vy=0.0, ore=False, kryptis=1)
a.bumbulo_fizika(b, 1 / 30, laikas[0], True)
tikrinti("pakeltas – bumbuliukas nepastumtas", abs(b["v"]) < 30 * a.k, b["v"])
e["verstuvas"] = 0.0
b.update(x=verst + b["r"] * 0.5, v=0.0, vy=0.0, ore=False)
a.bumbulo_fizika(b, 1 / 30, laikas[0], True)
tikrinti("nuleistas – stumia", b["v"] >= 60 * a.k * 0.99, b["v"])

print("7. Taikinys – pagal taikinio dydį")
nustatyti(sniego_senis=True, senio_kiekis=2, senio_dydziai=True); eiti(2)
s1, s2 = a.seniai
s1["taikinys_s"] = s2; s2["busena"] = "stovi"
tx, ty = a.senio_taikinys(s1, a.senio_Ps(s1))
tikrinti("taikinio aukštis – pagal jo Ps", abs(ty - (s2["y"] - sn.SENIO_H * a.senio_Ps(s2) * 0.4)) < 1e-6)

print("8. Gniūžtė į atbulą valytuvą – sustoja iškart")
random.seed(8); langai.clear()
nustatyti(valytuvai=True, valytuvu_kiekis=1); eiti(2)
e = a.valytuvai[0]
while e["busena"] != "vaziuoja": eiti(0.5)
x0 = 900.0; e.update(x=x0, atgal=1.0, pauze=0.0, sveikinasi=None, verstuvas=0.0)
Pe = a.valyt_Pe
dd = {"tipas": "gniuzte", "x": e["x"], "y": e["y"] - sn.VALYT_AUKSTIS * Pe / 2, "vx": 0.0, "vy": 0.0}
a.gniuzte_pataike_kitur(dd)
xs = e["x"]; eiti(0.3)
tikrinti("atsitraukimo viduryje sustojo", abs(e["x"] - xs) < 0.5 and e["atgal"] > 0, (e["x"] - xs, e["atgal"]))

print("9. Be snaigių – priklausomi nustatymai papilkėja")
nustatyti(egles=True, sniego_senis=True, senio_stovi=True, snaiges=False); root.update()
d_ = lambda k: "disabled" in a.valdikliai[k].state()
tikrinti("„Sniegas ant šakų“ papilkėjęs", d_("sniegas_ant_egliu"))
tikrinti("„Nuvalyti sniegą“ papilkėjusi", d_("nuvalyti"))
tikrinti("„Kaupimosi greitis“ papilkėjęs", d_("kaupimo_greitis"))
tikrinti("„Stovinčiam prisninga…“ papilkėjęs", d_("sniegas_ant_senio"))
tikrinti("patarimas – ⚠ dėl snaigių", "Snaigės" in (a.slankiklio_patarimas("sniegas_ant_egliu") or ""))
a.kint["snaiges"].set(True); a.pakeista("snaiges"); root.update()
tikrinti("įjungus – vėl aktyvūs", not d_("sniegas_ant_egliu") and not d_("nuvalyti") and not d_("kaupimo_greitis"))
a.kint["kaupti_apacioje"].set(False); a.pakeista("kaupti_apacioje"); a.kint["kaupti_languose"].set(False); a.pakeista("kaupti_languose")
tikrinti("nuėmus abi kaupimo varneles – „Nuvalyti sniegą“ papilkėja", d_("nuvalyti"))

print("10. Paslėpus – „Gūsis dabar“ ir „Žiburėliai dabar“ papilkėja")
nustatyti(egles=True, ziburelu_kiekis=2)
a.perjungti_rodyma(); root.update()
tikrinti("paslėpta – papilkėję", d_("gusis_dabar") and d_("ziburelis_dabar"))
a.perjungti_rodyma(); root.update()
tikrinti("parodyta – aktyvūs", not d_("gusis_dabar") and not d_("ziburelis_dabar"))

print("11. Dėklo „Išjungti sniegą“ – paruoštuko žymė iškart")
nn = dict(sn.numatytieji()); nn["kalba"] = a.n["kalba"]; a.taikyti_nustatymus(nn)
tikrinti("numatytieji – žymė", a.aktyvus_paruostukas() == sn.NUMATYTIEJI)
zym = []
for pl in a.paruostuku_mygtukai: pl.zymeti = (lambda taip, pl=pl: zym.append((pl.paruostukas, taip)))
a.perjungti_sniega()
tikrinti("žymė perskaičiuota iškart", (sn.NUMATYTIEJI, False) in zym, zym[:3])
a.perjungti_sniega()

print("12. Paruoštuko atšaukimas")
nustatyti(egles=True, egliu_kiekis=7, senio_kiekis=4, sniego_senis=True, kiekis=333)
pries = json.loads(json.dumps(a.n))
tikrinti("„↶ Atšaukti“ papilkėjęs, kol nėra ko", "disabled" in a.atsaukimo_mygtukas.state())
a.pritaikyti_paruostuka(1, klausti=False)
tikrinti("pritaikius – aktyvus", "disabled" not in a.atsaukimo_mygtukas.state())
tikrinti("paruoštukas pakeitė nustatymus", a.n != pries)
a.atsaukti_paruostuka(); root.update()
skir = {k for k in pries if pries[k] != a.n[k]}
tikrinti("atšaukus – nustatymai kaip prieš paruoštuką", not skir, skir)
tikrinti("atšaukus – vėl papilkėjęs", "disabled" in a.atsaukimo_mygtukas.state())
tikrinti("laukeliai rodo atkurtą reikšmę", str(a.kint["egliu_kiekis"].get()) == "7")

print("13. Valytuvai ant langų – tik kai ten kaupiasi sniegas")
random.seed(13); langai.clear(); langai.update({1: [200, 400, 1600, 900, False]})
nustatyti(valytuvai=True, valytuvu_kiekis=3, kaupti_languose=False); eiti(1)
tikrinti("nekaupiant – langų paviršių valytuvams nėra", all(p[0][0] == "zeme" for p in a.valyt_pavirsiai()))
nustatyti(valytuvai=True, valytuvu_kiekis=3, kaupti_languose=True); eiti(1)
tikrinti("kaupiant – langai yra", any(p[0][0] == "langas" for p in a.valyt_pavirsiai()))

print("14. Pakeltas verstuvas – sija prie korpuso lieka")
t0 = sn.valytuvo_tinklelis(0, False, 0); t3 = sn.valytuvo_tinklelis(0, False, 3)
tikrinti("10 stulpelis (sija) nepakeltas", [r[10] for r in t0] == [r[10] for r in t3])
tikrinti("ašmenys pakelti", [r[12] for r in t0][3:] == [r[12] for r in t3][:len(t3) - 3])
tikrinti("priekinis žibintas", sn.VALYT_SPALVOS["L"] in t0[4])

print("15. Mažas ekranas – langas telpa, skiltys slenkamos")
senas = a.monitoriai
a.monitoriai = [((0, 0, 1280, 720), (0, 0, 1280, 680))]
a.pritaikyti_lango_dydi(); root.update_idletasks()
tikrinti("slinkti galima", a.slinkti_galima)
tikrinti("lango aukštis ≤ darbo sritis", root.winfo_reqheight() + 40 <= 680 + 1, root.winfo_reqheight())
tikrinti("lango plotis ≤ darbo sritis", root.winfo_reqwidth() + 16 <= 1280 + 1, root.winfo_reqwidth())
a.monitoriai = [((0, 0, 3840, 2160), (0, 0, 3840, 2120))]
a.pritaikyti_lango_dydi(); root.update_idletasks()
tikrinti("dideliame ekrane – be slinkties", not a.slinkti_galima)
tikrinti("drobė lygiai skilčių dydžio", int(a.slinkties_drobe.cget("height")) == a.slinkties_vidus.winfo_reqheight())
a.monitoriai = senas

print("16. Išjungta „Sniego seniai“ – peržiūra nevilioja pačiupti")
nustatyti(sniego_senis=False); root.update()
tikrinti("be rankytės", str(a.senio_drobe.cget("cursor")) == "")
tikrinti("be „Pačiupkite už šaliko!“", not any(a.senio_drobe.type(i) == "text" for i in a.senio_drobe.find_all()))
nustatyti(sniego_senis=True); root.update()
tikrinti("įjungus – rankytė ir užrašas", str(a.senio_drobe.cget("cursor")) == "hand2"
         and any(a.senio_drobe.type(i) == "text" for i in a.senio_drobe.find_all()))

print("17. Piešimas: lemputės ir akys apkerpamos kaip senis")
tikrinti("apkirpti_staciakampi", sn.apkirpti_staciakampi((0, 0, 10, 10), (5, 5, 20, 20)) == (5, 5, 10, 10)
         and sn.apkirpti_staciakampi((0, 0, 5, 5), (5, 5, 9, 9)) is None)
langai.clear(); nustatyti(sniego_senis=True, senio_kiekis=1, senio_stovi=True, senio_lemputes=True); eiti(2)
s_ = a.seniai[0]
while s_["busena"] not in sn.SENIO_ANT_PAVIRSIAUS: eiti(0.5)
s_["x"] = 3.0  # už kairiojo krašto
SPEC_FR = SPEC["FillRect"]; blog = []
def fr(dc, r, br):
    r = getattr(r, "_obj", r)
    if r.left < 0 or r.bottom > a.vh: blog.append((r.left, r.top, r.right, r.bottom))
    return SPEC_FR(dc, r, br)
SPEC["FillRect"] = fr
s_["busena"] = "nukrenta"; s_["t"] = 0.0
a.piesti_senius([], True)
SPEC["FillRect"] = SPEC_FR
tikrinti("nieko nepiešiama už ekrano", not blog, blog[:3])

print(f"{sum(REZ)}/{len(REZ)}")
root.destroy()
