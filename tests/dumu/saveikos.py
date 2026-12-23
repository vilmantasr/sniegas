"""Sąveikų bandymai (saveikos_testas.py, nuo 13.04): visa programa su netikru Windows API. Nukritęs senis pašokdina
žaisliukus; gumulas ant senio galvos (susiūbuoja, „apči“, tik ne tolimesnio lango seniui); pustymas nuo langų
(dulkės – lango gylyje, nusėda ant langų); kylantis srautas gūsio priekyje; sniegas ant eglių prisninga ir nupučiamas.
Paskutinė eilutė – „praėjo/iš viso“."""
from tkinter import messagebox
import math
for nm in ("showinfo", "showerror", "showwarning"): setattr(messagebox, nm, lambda *a_, **k: None)
ZK = []
sn.ZURNALAS.rasyti = lambda t, visada=False: ZK.append(t) if t.startswith("KLAIDA") else None
laikas = [time.perf_counter()]
sn.time.perf_counter = lambda: laikas[0]
a.kadras = lambda: None
a.sargai_visada = True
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
    nn = dict(sn.numatytieji()); nn.update(sniego_senis=True, senio_kiekis=1, senio_dydziai=False, senio_stovi=False,
                                           valytuvai=False, zaisliukai=False, egles=False, girliandos=False)
    nn.update(kw); a.taikyti_nustatymus(nn); a.langai_judejo = True
def eiti(sek, f=None):
    for i in range(int(sek * 30)):
        laikas[0] += 1 / 30; a._kadras()
        if i % 10 == 0: root.update()
        if f: f(i)
def langas(t_):  # lango (st) su viršumi ties t_ (fake API gali paslinkti px)
    return min(a.langai.items(), key=lambda kv: abs(kv[1]["t"] - t_))
# 14.22: savas kaupiamasis skaitiklis – programos d_ivykiai kas minutę (suvestinėje) nunulinamas, todėl ilgai
# veikiant skirtumas „po − prieš“ būdavo neigiamas (gumulo patikros kartais nepraeidavo, pvz. [-2])
_IVYKIAI = {}
_ivykis_o = a.ivykis
def _ivykis(kas):
    _IVYKIAI[kas] = _IVYKIAI.get(kas, 0) + 1
    _ivykis_o(kas)
a.ivykis = _ivykis
def ivykiai(): return dict(_IVYKIAI)
vejo_zingsnis = a.vejo_zingsnis
def vejas(v):  # pastovus vėjas (be gūsių); None – vėl įprastas
    if v is None:
        a.vejo_zingsnis = vejo_zingsnis
    else:
        a.vejo_zingsnis = lambda dt: None; a.vejas = float(v)

# 1. Nukritęs senis pašokdina šalia gulintį žaisliuką
random.seed(1); langai.clear()
nustatyti(zaisliukai=True, zaisliuku_kiekis=1, zaisliuku_dingsta=False); eiti(8)
b = a.zaisliukai[0]
v0 = []; _sp = a.smugis_pasokdina
def _sp_w(s__, x_, smugis, Ps):  # smūgio akimirką: žaisliuko greičio pokytis (jei tuo metu jis ne ore)
    v, ore = b["v"], b["ore"]
    _sp(s__, x_, smugis, Ps)
    if not ore: v0.append(((b["v"] - v) * (1 if b["x"] >= x_ else -1), b["vy"] if b["ore"] else 0.0))  # + – nuo senio
a.smugis_pasokdina = _sp_w
for _k in range(4):  # žaisliukas kartais pats pašoka – tada bandoma iš naujo
    for _ in range(200):
        if b["busena"] == "rieda" and not b["ore"] and b.get("pav") and b["pav"][0] == "zeme": break
        eiti(0.2)
    s_ = a.seniai[0]
    s_.update(busena="krenta", x=b["x"] + 25, y=b["y"] - 500, vy=600.0, vx=0.0, pav=None, st=None, iskris=None)
    eiti(1.5)
    if v0: break
a.smugis_pasokdina = _sp
tikrinti("smūgis: žaisliukas pašoko", v0 and v0[0][1] < -50 * a.k, v0)
tikrinti("smūgis: stumtelėtas į šalį nuo senio", v0 and v0[0][0] > 0, v0)

# 2. Gumulas ant galvos: vaikštantis susiūbuoja; „Tik stovi vietoje“ – sniego daugiau, kartais „apči“
random.seed(2); langai.clear()
langai.update({2: [200, 700, 1600, 1100, False], 1: [300, 450, 900, 900, False]})  # žemesnis – virš aukštesnio
nustatyti(senio_stovi=False); eiti(2)
h2, st2 = langas(700); h1, st1 = langas(450)
s_ = a.seniai[0]
def padeti(x_, y_):
    s_.update(busena="krenta", x=x_, y=y_, vy=0.0, vx=0.0, pav=None, st=None, iskris=None); eiti(3)
def gumulas(t_):
    Po = a.senio_Ps(s_)
    galva = s_["y"] - sn.senio_aukstis_langeliais(a.senio_puosmena(s_), False) * Po
    d = {"x": s_["x"] + 1, "y": galva - 40, "vx": 0.0, "vy": 60.0, "gyv": 5.0, "kiekis": 2.0, "sena": None, "dyd": 3,
         "l": True, "is_lango": t_}
    a.valyt_daleles.append(d); return d
padeti(1200.0, 600.0)
tikrinti("gumulas: senis ant žemesnio lango", s_["pav"] == ("langas", h2) and s_["busena"] in sn.SENIO_ANT_PAVIRSIAUS,
         (s_["pav"], s_["busena"]))
s_["x_buvo"] = s_["x"]
d = gumulas(st1["t"]); bus = []
eiti(1, lambda i: bus.append(s_["busena"]))
tikrinti("gumulas: vaikštantis susiūbavo", "nukrenta" in bus, bus[:8])
tikrinti("gumulas: dingo (sutyžo ant galvos)", all(x is not d for x in a.valyt_daleles))
# senis ant aukštesnio (tolimesnio) lango: arčiau krentantis gumulas pro jį praskrenda
padeti(600.0, 300.0)
tikrinti("gumulas: senis ant aukštesnio lango", s_["pav"] == ("langas", h1), s_["pav"])
pr = ivykiai().get("seniai: gumulas ant galvos", 0)
gumulas(st2["t"]); bus = []; eiti(1.5, lambda i: bus.append(s_["busena"]))
tikrinti("gumulas: arčiau esantis (žemesnio lango) – nepataiko", ivykiai().get("seniai: gumulas ant galvos", 0) == pr
         and "nukrenta" not in bus, bus[:6])
# „Tik stovi vietoje“: nesusiūbuoja, sniego ant galvos daugiau; su tikimybe 1 – „apči“
nustatyti(senio_stovi=True, sniegas_ant_senio=True); eiti(1); padeti(1200.0, 600.0)
sn.SENIO_GUMULO_APCI = (0.0, 0.0); s_["sniegas"] = 0.3
gumulas(st1["t"]); bus = []; eiti(1, lambda i: bus.append(s_["busena"]))
tikrinti("gumulas: stovintis nesusiūbuoja, sniego daugiau", "nukrenta" not in bus and s_.get("sniegas", 0) > 0.45,
         (bus[::6], round(s_.get("sniegas", 0), 2)))
sn.SENIO_GUMULO_APCI = (1.0, 0.0); eiti(sn.SENIO_GUMULO_PERTRAUKA)
gumulas(st1["t"]); bus = []; eiti(2, lambda i: bus.append(s_["busena"]))
tikrinti("gumulas: stovintis – „apči“", "ciaudi" in bus, bus[::6])
# to paties lango gumulas (valytuvas išpylė šalia) – ne „nukrito nuo aukštesnio lango“: nepataiko
eiti(sn.SENIO_GUMULO_PERTRAUKA); pr = ivykiai().get("seniai: gumulas ant galvos", 0)
gumulas(st2["t"]); eiti(1.5)
tikrinti("gumulas: to paties lango – nepataiko", ivykiai().get("seniai: gumulas ant galvos", 0) == pr)
# keli gumulai iš eilės – ne dažniau kaip kas SENIO_GUMULO_PERTRAUKA s
gumulas(st1["t"]); eiti(0.5); gumulas(st1["t"]); eiti(1.5)
tikrinti("gumulas: du iš eilės – pataiko tik pirmas", ivykiai().get("seniai: gumulas ant galvos", 0) == pr + 1,
         ivykiai().get("seniai: gumulas ant galvos", 0) - pr)
sn.SENIO_GUMULO_APCI = (0.4, 20.0)

# 3. Pustymas nuo langų: stiprus vėjas, dulkės – lango gylyje, nusėda ant langų
random.seed(3); langai.clear()
langai.update({2: [300, 800, 1700, 1100, False], 1: [200, 500, 1000, 1000, False]})
nustatyti(senio_kiekis=0, sniego_senis=False, kaupimo_greitis=800); eiti(20)
st1 = langas(500)[1]
pries = sum(st1["h"]); vejas(8.0)
dalys = []; ant_lango_piesta = []
f0 = a.piesti_pustomas
def pp(i_langa, visas, lange=None, gylis=None):
    pries = {id(p): p.get("sena") for p in a.pustomos}
    r = f0(i_langa, visas, lange, gylis)
    if lange is False:  # ekrano apačios praėjimas: kurios nupieštos (pasikeitė „sena“)
        ant_lango_piesta.extend(p for p in a.pustomos if p.get("is_lango") is not None and p.get("sena") is not None
                                and p.get("sena") is not pries.get(id(p)))
    return r
a.piesti_pustomas = pp
eiti(6, lambda i: dalys.append(sum(1 for p in a.pustomos if p.get("is_lango") is not None)))
a.piesti_pustomas = f0
tikrinti("pustymas: nuo lango keliamos dulkės", max(dalys) > 5 and ivykiai().get("langai: pustoma nuo lango", 0) > 5, max(dalys))
tikrinti("pustymas: lango dulkės nepiešiamos ekrano apačios gylyje", not ant_lango_piesta, len(ant_lango_piesta))
vejas(0.0); eiti(8)
tikrinti("pustymas: nurimus dulkių nelieka", not [p for p in a.pustomos if p.get("is_lango") is not None],
         len(a.pustomos))
vejas(None)

# 4. Gūsio priekyje oras kyla: dalis snaigių trumpam juda aukštyn
random.seed(4); langai.clear()
nustatyti(senio_kiekis=0, sniego_senis=False, vejas_ijungtas=True, gusiai=0); eiti(5)
vejas(0.0); eiti(3)
def kyla():
    y0 = [f[sn.SY] for f in a.snaiges]; eiti(1 / 30)
    return sum(1 for f, y in zip(a.snaiges, y0) if f[sn.SY] < y - 0.2) / max(1, len(y0))
ramu = max(kyla() for _ in range(30))
for v in range(1, 9):  # vėjas sustiprėja per ~1 s
    a.vejas = float(v); eiti(4 / 30)
gusis = max(kyla() for _ in range(60))
tikrinti("gūsis: kylantis srautas atsiranda", a.__dict__.get("_kilimas") is not None, None)
tikrinti("gūsis: aukštyn juda daugiau snaigių nei ramiu oru", gusis > ramu + 0.05, (round(ramu, 2), round(gusis, 2)))
eiti(6)
tikrinti("gūsis: vėjui nusistovėjus srautas nuslopsta", a.__dict__.get("_kilimas") is None, None)
# vėjas pereina per 0 (krypties pasikeitimas) – vejo_juostos „apsiverčia“, bet tai ne gūsis
a.vejas = 0.4; eiti(4); a.vejas = -0.4; eiti(1 / 30)
_k = a.__dict__.get("_kilimas")
tikrinti("gūsis: vėjui perėjus per 0 – kylančio srauto nėra", not _k or max(_k) < 2 * a.k, _k and round(max(_k), 1))
vejas(None)

# 5. Sniegas ant eglių: prisninga pakopomis, stipriu vėju nupučiamas (dulkės nuo šakų)
random.seed(5); langai.clear()
nustatyti(senio_kiekis=0, sniego_senis=False, egles=True, sniegas_ant_egliu=True, kaupimo_greitis=800); vejas(0.0)
a.egliu_sniegas = 0.0
for e in a.egles: e["sniegas"] = 0.0
eiti(1)
pak0 = {e.get("sniego_pakopa") for e in a.egles}
eiti(35)
pak1 = {e.get("sniego_pakopa") for e in a.egles}
a.egliu_sniegas = 0.99
for e in a.egles: e["sniegas"] = 0.99  # 14.4: kiekviena eglė – savo lygiu
eiti(3)
pak3 = {e.get("sniego_pakopa") for e in a.egles}
tikrinti("eglės: sniegas prisninga pakopomis (iki visų)", pak0 == {0} and min(pak1) >= 2 and pak3 == {sn.EGLIU_SNIEGO_PAKOPOS},
         (pak0, pak1, pak3))
tikrinti("eglės: matomų juostelių daugėja", all(len(sn.egles_sniegas(dict(e, sniego_pakopa=2))) < len(sn.egles_sniegas(e))
                                                for e in a.egles if e.get("snieg")))
# perdėliojus eglės lieka tiek pat apsnigtos (ne visos iš karto, ne plikos)
a.perdelioti_egles(); eiti(0.5)
tikrinti("eglės: perdėliotos – tiek pat apsnigtos", {e.get("sniego_pakopa") for e in a.egles} == {sn.EGLIU_SNIEGO_PAKOPOS},
         {e.get("sniego_pakopa") for e in a.egles})
vejas(8.0); dulk = []
eiti(20, lambda i: dulk.append(sum(1 for p in a.pustomos if p.get("egle"))))
pak2 = {e.get("sniego_pakopa") for e in a.egles}
tikrinti("eglės: stiprus vėjas nupučia (ne iki galo)", pak2 and max(pak2) < sn.EGLIU_SNIEGO_PAKOPOS and min(pak2) >= 2, pak2)
tikrinti("eglės: nuo šakų pakyla dulkės", max(dulk) > 0, max(dulk))
a.nuvalyti(); eiti(0.2)
tikrinti("eglės: nuvalius sniegą – ir nuo šakų", {e.get("sniego_pakopa") for e in a.egles} == {0}, {e.get("sniego_pakopa") for e in a.egles})
vejas(None)

# 6. Spalvoti blizgesiai: šalia šviečiančios eglės lemputės – jos spalvos, toli – įprasti
random.seed(6); langai.clear()
nustatyti(senio_kiekis=0, sniego_senis=False, egles=True, egliu_lemputes=True, egliu_mirksi=False); vejas(0.0); eiti(1)
e = a.egles[0]; r_, c_, sp_, _ = e["lemp"][0]
lx, ly = e["x0"] + (c_ + 0.5) * e["s"], e["y0"] + (r_ + 0.5) * e["s"]
arti = [a.blizgesio_spalva(lx + 3, ly + 3) for _ in range(200)]
toli = [a.blizgesio_spalva(lx, ly - 2000) for _ in range(50)]
tikrinti("blizgesiai: prie lemputės – jos spalvos", sum(1 for x in arti if x == sn._maisyti(sp_, "#ffffff", 0.25)) > 150,
         sum(1 for x in arti if x))
tikrinti("blizgesiai: toli nuo lempučių – įprasti", not any(toli))
eiti(10); spalv = [b_.get("spalva") for b_ in a.blizgesiai]
tikrinti("blizgesiai: piešiami be klaidų (su spalvomis)", not ZK and not KLAIDOS)
vejas(None)

# 8. Glotnios snaigės: tolimos pusiau permatomos (lentelė), artimos – ne
z_ = sn.TIPU_GYLIS
tol = min(range(len(sn.TIPAI)), key=lambda t: z_[t]); art = max(range(len(sn.TIPAI)), key=lambda t: z_[t])
lt = sn.alfa_toli_lentele(tol)
tikrinti("glotnios: toliausia – ~45 % dengimo, artimiausia – nepermatoma", lt is not None and abs(lt[255] - 115) <= 2
         and sn.alfa_toli_lentele(art) is None, (lt and lt[255]))

# 9. Išeinantis pro ekrano kraštą senis, įjungus „Tik stovi vietoje“, grįžta į ekraną (nenukrenta už jo)
random.seed(9); langai.clear()
nustatyti(senio_kiekis=1, senio_stovi=False, egles=False); eiti(3)
s_ = a.seniai[0]
for _ in range(100):
    if s_.get("pav") and s_["pav"][0] == "zeme" and s_["busena"] in sn.SENIO_ANT_PAVIRSIAUS: break
    eiti(0.2)
r1 = a.zemes_ruozai[s_["pav"][1]][0] * sn.STULPELIS
s_.update(busena="eina", x=r1 - 15.0, kryptis=-1, iseina=True, tikslas_x=None)
pr = ivykiai().get("seniai: nukrito nuo žemės", 0)
a.n["senio_stovi"] = True; eiti(4)
tikrinti("išeinantis + „Tik stovi vietoje“: grįžta, nenukrenta", ivykiai().get("seniai: nukrito nuo žemės", 0) == pr
         and s_["x"] >= r1, (round(s_["x"]), r1, s_["busena"]))
a.n["senio_stovi"] = False

# 10. Eglių įvairovė (13.05): vos vos skirtingos spalvos, dalis – ilgesniu kamienu; šakos tokio pat dydžio
random.seed(10); langai.clear()
nustatyti(senio_kiekis=0, sniego_senis=False, egles=True, egliu_kiekis=40); eiti(1)  # 40 – kad ilgų tikrai būtų
sp = {e["spalvos"][0] for e in a.egles}
ilgi = [e for e in a.egles if e.get("eil")]
tikrinti("eglės: spalvos skiriasi", len(sp) >= 0.8 * len(a.egles), (len(sp), len(a.egles)))
tikrinti("eglės: dalis – ilgesniu kamienu (3 langeliai)", 0 < len(ilgi) < len(a.egles) and
         all(len(e["eil"]) == len(sn.EGLIU_SABLONAI[e["sab"]]) + 1 and e["eil"][-1].strip(".") == "n" for e in ilgi),
         (len(ilgi), len(a.egles)))
_e = ilgi[0] if ilgi else a.egles[0]
_kx = _e["x0"] + (len(sn.egles_sablonas(_e)[0]) // 2 + 0.5) * _e["s"]; _ky = _e["ribos"][3] - 2
tikrinti("eglės: ilgesnis kamienas – eglės dalis (dengia)", sn.egle_dengia(_e, _kx, _ky), (_kx, _ky))
tikrinti("eglės: skirtumas mažas (žalia lieka žalia)", all(abs(int(e["spalvos"][0][3:5], 16) - int(sn.EGLIU_ATSPALVIAI[a.n["egliu_atspalvis"]][0][3:5], 16)) < 0x20
         for e in a.egles))  # 15.10: numatytoji spalva – tamsesnė

# 11. Pastabų pataisymai (13.05)
class _Iv:  # pelės įvykis
    def __init__(self, x, y): self.x_root, self.y_root = x + a.vx, y + a.vy
random.seed(11); langai.clear()
nustatyti(senio_kiekis=1); eiti(1)
s_ = a.seniai[0]
s_.update(busena="krenta", x=600.0, y=100.0, vy=0.0, vx=0.0, pav=None, st=None, iskris="zeme", iskris_xy=(600.0, 900.0),
          apsisukti=True, jega="silpnai", pasemta=True)
a.senis_paimtas(s_, _Iv(600, 80)); a.senis_tempiamas(s_, _Iv(640, 80))
tikrinti("pačiuptas iškrintantis senis – be iškritimo ir pusiau atliktų veiksmų žymių",
         s_["busena"] == "kabo" and not s_.get("iskris") and not s_.get("iskris_xy") and not s_.get("apsisukti")
         and not s_.get("jega") and not s_.get("pasemta"), {k: s_.get(k) for k in ("busena", "iskris", "apsisukti", "jega")})
a.senis_paleistas(s_, _Iv(640, 80)); eiti(1)
_pn = sn.paruostuko_nustatymai(dict(sn.PARUOSTUKAI[0][1]))
tikrinti("paruoštukai atstato „Kaupti ekrano apačioje“", _pn.get("kaupti_apacioje") is True, _pn.get("kaupti_apacioje"))
_mon = a.monitoriai[0][0]
tikrinti("pusiau už ekrano nustumtas langas – vis dar ekrane", a.ant_ekrano_atkarpos(_mon[2] - 400, _mon[2] + 600, 500)
         and not a.ant_ekrano_atkarpos(_mon[2] - 40, _mon[2] + 600, 500))
# 14.34: tarp tolimesnio ir artimesnio lango (langu_grupes sukuria dalelių grupę tolimesnis + 0,5), ne artimesnio grupėje
tikrinti("uždaryto lango dalelė – tarp tolimesnio ir artimesnio lango grupių",
         a.daleles_grupe({"is_lango": 333}, [251, 251.5, 401, 601]) == 251.5
         and a.daleles_grupe({"is_lango": 200}, [250.5, 251, 401]) == 250.5)

# 12. Antros pastabų dalies pataisymai (13.05)
random.seed(12)
_ats = 0
for _ in range(600):
    _s = {"busena": "konfeti", "t": 0.0, "kryptis": 1, "x": 500.0}
    sn.senio_veiksmo_eiga(_s, lambda l: (500.0, 500.0), 1.0, (0, 1920), (0, 1080), [])
    _ats += _s["kryptis"] == -1
tikrinti("konfeti: maždaug trečdalį kartų senis atsisuka", 0.25 < _ats / 600 < 0.42, _ats / 600)
# vienas virš kito esantys monitoriai: viršutinio ekrano langas – daiktai ant jo telpa
_mon0, _vy0 = a.__dict__.get("monitoriai"), a.vy
a.monitoriai, a.vy = [((0, -1080, 1920, 0), (0, -1080, 1920, -40)), ((0, 0, 1920, 1080), (0, 0, 1920, 1040))], -1080
_st = {"l": 300, "r": 900, "t": 500, "B": 0}  # ekrano y = 500 - 1080 → viršutiniame monitoriuje
tikrinti("vertikalūs monitoriai: ant viršutinio ekrano lango daiktai telpa", a.lange_telpa(_st, 100))
_st = {"l": 300, "r": 900, "t": 1130, "B": 0}  # apatinio monitoriaus pačiame viršuje – netelpa
tikrinti("vertikalūs monitoriai: apatinio ekrano viršuje – netelpa", not a.lange_telpa(_st, 100))
a.monitoriai, a.vy = _mon0, _vy0
# eglių skilties ↺: 20–40 → 60–120 (mažesnė riba neapribojama senąja didesne), net kai fokusas laukelyje
nustatyti(egles=True, egliu_min=20, egliu_max=40); eiti(0.5)
# 13.53 (iš „Gemini“ testų): fokusas – pakaitalu (focus_force priklausė nuo lango tvarkyklės; Windows krisdavo)
_fg0 = root.focus_get
_ask = messagebox.askyesno; messagebox.askyesno = lambda *a_, **k: True
try:
    root.focus_get = lambda: a.valdikliai["egliu_min"]
    a.atkurti_skilti("egles", "Eglutės"); root.update()
finally:
    messagebox.askyesno = _ask; root.focus_get = _fg0
tikrinti("eglių ↺: abi ribos – numatytosios", (a.n["egliu_min"], a.n["egliu_max"]) == (sn.NUMATYTI["egliu_min"],
         sn.NUMATYTI["egliu_max"]) and a.kint["egliu_min"].get() == str(sn.NUMATYTI["egliu_min"]),
         (a.n["egliu_min"], a.n["egliu_max"], a.kint["egliu_min"].get()))
# 13.12: kitame (dar numatytajame) laukelyje – nebaigtas įvesti tekstas už ribų; ↺ jo nebepritaiko
nustatyti(egles=True, egliu_kiekis=15); eiti(0.5)
_ask = messagebox.askyesno; messagebox.askyesno = lambda *a_, **k: True
_fg0 = root.focus_get
try:
    root.focus_get = lambda: a.valdikliai["egliu_min"]
    a.kint["egliu_min"].set("1"); root.update()
    a.atkurti_skilti("egles", "Eglutės"); root.update()
    root.focus_get = lambda: a.valdikliai["egliu_kiekis"]
    a.baigti_ivedima("egliu_min"); root.update()  # išėjus iš laukelio (FocusOut)
finally:
    messagebox.askyesno = _ask; root.focus_get = _fg0
tikrinti("↺: nebaigtas įvesti tekstas kitame laukelyje nepritaikomas", a.n["egliu_min"] == sn.NUMATYTI["egliu_min"]
         and a.kint["egliu_min"].get() == str(sn.NUMATYTI["egliu_min"]) and not a.skiltis_pakeista("egles"),
         (a.n["egliu_min"], a.kint["egliu_min"].get()))
# bylos su visais nuliais (žaisliukų raštai, spalvos, dingimai) – numatytosios
import json as _js, tempfile as _tf
_b = sn.Path(_tf.mkdtemp()) / "n.json"
_b.write_text(_js.dumps({"zaisliuku_rastai": [0] * 4, "zaisliuku_spalvos": [0] * 14, "zaisliuku_dingimai": [0] * 4}), encoding="utf-8")
_n = a.ikelti_nustatymus(_b)
tikrinti("nustatymai: visi nuliai žaisliukų sąrašuose – numatytieji", all(_n[k] == sn.NUMATYTI[k] for k in
         ("zaisliuku_rastai", "zaisliuku_spalvos", "zaisliuku_dingimai")))
# iki 13.09 byla (be „senio_pirstines“): stovintiems seniams – pirštinės; byloje „false“ – paliekama
_b.write_text(_js.dumps({"senio_stovi": True}), encoding="utf-8")
_n1 = a.ikelti_nustatymus(_b)
_b.write_text(_js.dumps({"senio_stovi": True, "senio_pirstines": False}), encoding="utf-8")
_n2 = a.ikelti_nustatymus(_b)
tikrinti("nustatymai: sena byla su „Tik stovi vietoje“ – pirštinės įjungiamos; pasirinktas „ne“ – lieka",
         _n1["senio_pirstines"] is True and _n2["senio_pirstines"] is False, (_n1["senio_pirstines"], _n2["senio_pirstines"]))
# našumo testo metu dėklas: nustatymai neatsidaro, paruoštukai nepritaikomi; „Išjungti“ – lieka
_rod, _par, _bai = a.rodyti_nustatymus, a.pritaikyti_paruostuka, a.baigti
_kv = []
a.rodyti_nustatymus = lambda: _kv.append("rodyti"); a.pritaikyti_paruostuka = lambda *x, **k: _kv.append("paruostukas")
a.baigti = lambda: _kv.append("baigti")
a.testas = {"dummy": True}
try:
    a.deklo_ivykiai[:] = [sn.WM_LBUTTONUP, sn.WM_MBUTTONUP]
    a.meniu_komandos[:] = [1, 2, sn.MENIU_PARUOSTUKAI + 1, 3]
    _vp, _si = a.vartotojas_paslepe, a.sniegas_isjungtas
    a.tikrinti_deklo_ivykius()
    tikrinti("našumo testo metu dėklas: tik „Išjungti“", _kv == ["baigti"] and a.vartotojas_paslepe == _vp
             and a.sniegas_isjungtas == _si, _kv)
    # 13.12: meniu testo metu – papilkinta būsena ir „Išjungti“ (ne visi punktai)
    _gija = []
    _th = sn.threading.Thread
    sn.threading.Thread = lambda target, args=(), kwargs=None, daemon=None: type(
        "T", (), {"start": lambda self_: _gija.append((args, kwargs or {}))})()
    try:
        a.meniu_atidarytas = False; a.deklo_meniu()
    finally:
        sn.threading.Thread = _th; a.meniu_atidarytas = False
    tikrinti("našumo testo metu dėklo meniu: tik būsena ir „Išjungti“", _gija and _gija[0][1].get("testas")
             and len(_gija[0][0][0]) == 2, _gija)
finally:
    a.__dict__.pop("testas", None)
    a.rodyti_nustatymus, a.pritaikyti_paruostuka, a.baigti = _rod, _par, _bai
# tempiamas tuščias langas: nesvarių sričių nebeprideda, kopų forma ta pati
random.seed(13); langai.clear()
nustatyti(senio_kiekis=0, sniego_senis=False); langai[0x77] = [400, 400, 1000, 800, False]; eiti(0.5)
_st0 = a.langai[0x77]
_pr = _st0["profilis"]
_st0["h"][:] = [0.0] * len(_st0["h"]); _st0.pop("ledas", None)  # tuščias (sniegas nubyrėjo pirmu tempimo žingsniu)
a.nesvarios_sritys = []
langai[0x77] = [420, 400, 1020, 800, False]; a.langai_judejo = True
a.perskaityti_langus()
tikrinti("tuščias langas pajudėjo: perpiešimo nereikia, kopų forma ta pati",
         not a.nesvarios_sritys and a.langai[0x77]["profilis"] is _pr, a.nesvarios_sritys)
langai.clear(); a.perskaityti_langus()

# 13. Paskutinio audito pataisymai (13.06)
random.seed(14)
_ats = 0
for _ in range(300):
    _s = {"busena": "konfeti", "t": 0.0, "kryptis": 1, "x": 5.0, "iseina": True}
    sn.senio_veiksmo_eiga(_s, lambda l: (5.0, 500.0), 1.0, (0, 1920), (0, 1080), [])
    _ats += _s["kryptis"] == -1
tikrinti("konfeti: išeinantis pro kraštą neatsisuka", _ats == 0, _ats)
# laukelyje paliktas nepritaikytas (per mažas) skaičius neperrašo paruoštuko / ↺ reikšmės, išėjus iš laukelio
nustatyti(egles=True); eiti(0.3)
_fg0 = root.focus_get
try:
    root.focus_get = lambda: a.valdikliai["egliu_min"]
    a.kint["egliu_min"].set("1"); root.update()
    _buvo = a.n["egliu_min"]
    a.nustatyti_laukelius({"egliu_min": sn.NUMATYTI["egliu_min"]}); root.update(); root.update()
finally:
    root.focus_get = _fg0
tikrinti("laukelyje nebaigtas rinkti tekstas paruoštuko neperrašo", _buvo == sn.NUMATYTI["egliu_min"]
         and a.n["egliu_min"] == sn.NUMATYTI["egliu_min"] and a.kint["egliu_min"].get() == str(sn.NUMATYTI["egliu_min"]),
         (_buvo, a.n["egliu_min"], a.kint["egliu_min"].get()))
# testo metu meniu gija prideda „Išjungti“ tuo metu, kai tvarkomi kiti įvykiai – nedingsta
class _Saras(list):
    def pop(self, *x):
        v = super().pop(*x)
        if v == sn.WM_LBUTTONUP: a.meniu_komandos.append(3)
        return v
_bai, _kv = a.baigti, []
a.baigti = lambda: _kv.append("baigti"); a.testas = {"dummy": True}
_iv0 = a.deklo_ivykiai
try:
    a.deklo_ivykiai = _Saras([sn.WM_LBUTTONUP]); a.meniu_komandos[:] = [1]
    a.tikrinti_deklo_ivykius()
    tikrinti("testo metu „Išjungti“, pridėtas tvarkant kitus įvykius, nedingsta", _kv == ["baigti"], _kv)
finally:
    a.__dict__.pop("testas", None); a.baigti = _bai; a.deklo_ivykiai = _iv0

# 14. Dar vieno audito pataisymai (13.06)
import threading as _th
# klaida našumo testo etape – testas nutraukiamas, viskas grąžinama
nustatyti(senio_kiekis=0, sniego_senis=False); eiti(0.2)
_pr = dict(a.n); _ev = _th.Event(); _ts, _kl = a.testo_sniegas, a.klaida_parodyta
a.testo_sniegas = lambda: 1 / 0
a.testas = {"pradiniai": _pr, "etapai": [("x", {"kiekis": 5}, None)], "rez": [], "stabdyti": _ev, "gpu": {"pav": ""},
            "meginiai": [], "pradzia": "x", "paslepe": False}
try:
    a.testo_etapas(0); root.update()
finally:
    a.testo_sniegas = _ts
tikrinti("klaida testo etape: testas nutrauktas, nustatymai grąžinti", "testas" not in a.__dict__ and _ev.is_set()
         and a.n.get("kiekis") == _pr.get("kiekis") and not a.vartotojas_paslepe)
KLAIDOS[:] = [k_ for k_ in KLAIDOS if "ZeroDivision" not in str(k_)]; ZK[:] = [k_ for k_ in ZK if "ZeroDivision" not in k_]
a.klaida_parodyta = _kl
# žurnalo pervadinimas nepavyko (byla užrakinta) – rašoma toliau
_d = sn.Path(_tf.mkdtemp()); _z = sn.Zurnalas(_d / "z.log"); _z.MAKS = 10
(_d / "z.log").write_text("x" * 50, encoding="utf-8")
_rp = sn.Path.replace
def _blogas(self, *x): raise PermissionError("užrakinta")
sn.Path.replace = _blogas
try:
    _z.rasyti("BANDYMAS")
finally:
    sn.Path.replace = _rp
tikrinti("žurnalas: nepavykus pervadinti – rašoma toliau", "BANDYMAS" in (_d / "z.log").read_text(encoding="utf-8"))
# valytuvas nenusileidžia ant lango, siauresnio nei 3 tarpai (iš ten kitą kadrą išvyktų ir vėl kristų)
random.seed(15); langai.clear()
nustatyti(senio_kiekis=0, sniego_senis=False, valytuvai=True); eiti(0.5)
_tp = a.valyt_tarpas(); _w = int(2.5 * _tp)
langai[0x88] = [800, 500, 800 + _w, 700, False]; a.langai_judejo = True; eiti(0.3)
_st = a.langai.get(0x88)
_e = a.valytuvai[0]
_e.update(busena="krenta", x=800 + _w / 2 - a.vx, y=_st["t"] - 50 if _st else 400.0, vy=0.0, pav=None, st=None)
for _ in range(30):
    a.valyt_kristi(_e, 1 / 30)
    if _e["busena"] != "krenta": break
tikrinti("valytuvas: ant per siauro lango nenusileidžia", _st is not None and not (_e.get("pav") or ("",))[0] == "langas",
         (_e["busena"], _e.get("pav"), _w))
langai.clear(); a.perskaityti_langus()

# 15. 13.07: nutraukto testo laikmatis neįsiterpia į naują; automatinis paleidimas – ir pagal datą; kablelis ataskaitoje
_A = {"stabdyti": _th.Event()}; _B = {"stabdyti": _th.Event()}
a.testas = _B
_kv = []
_tm, _ti = a._testo_matuoti, a._testo_irasyti
a._testo_matuoti = lambda i: _kv.append(("m", i)); a._testo_irasyti = lambda i: _kv.append(("i", i))
try:
    a.testo_matuoti(0, _A); a.testo_irasyti(0, _A); a.testo_matuoti(1, _B)
finally:
    a._testo_matuoti, a._testo_irasyti = _tm, _ti; a.__dict__.pop("testas", None)
tikrinti("nutraukto testo laikmatis naujam testui nesuveikia", _kv == [("m", 1)], _kv)
_d = sn.Path(_tf.mkdtemp())
_rez = {}
_ai, _na = sn.autostartas_ijungtas, sn.nustatyti_autostarta
sn.nustatyti_autostarta = lambda on: _rez.__setitem__("nustatyta", on)
try:
    _data = sn.DATA.replace("-", "")
    for _vardas, _turi in ((f"Sniegas_{int(_data) - 1}_v{sn.VERSIJA}.pyw", True),
                           (f"Sniegas_{int(_data) + 1}_v{sn.VERSIJA}.pyw", False),
                           (f"Sniegas_20200101_v99.99.pyw", False)):
        (_d / _vardas).write_text("", encoding="utf-8"); _rez.clear()
        sn.autostartas_ijungtas = lambda v=_vardas: f'"pythonw.exe" "{_d / v}"'
        a.atnaujinti_autostarto_kelia()
        tikrinti(f"automatinis paleidimas: {_vardas} → {'nukreipiama' if _turi else 'neliečiama'}",
                 bool(_rez.get("nustatyta")) == _turi, _rez)
finally:
    sn.autostartas_ijungtas, sn.nustatyti_autostarta = _ai, _na
_t = a.nasumo_ataskaita({"rez": [{"pav": "x", "paslepta": False, "ks": 60.0, "darbas": 8.76, "p95": 4.0, "fizika": 0.4,
                                  "piesimas": 2.0, "ekranas": 0.5, "cpu": 20, "w": 12.5, "mhz": 400}],
                         "pradzia": "x", "gpu": {"pav": ""}})
tikrinti("našumo ataskaita lietuviškai – dešimtainis kablelis", sn.KALBA != "lt" or ("8,76" in _t and "8.76" not in _t),
         sn.KALBA)

# 16. Gniūžtė pataiko į žaisliuką ir valytuvą; valytuvas pasisveikina su seniu (13.08)
random.seed(17); langai.clear()
nustatyti(senio_kiekis=1, zaisliukai=True, zaisliuku_kiekis=1, valytuvai=True, valytuvu_kiekis=1, egles=False); eiti(8)
_b = a.zaisliukai[0]
for _ in range(60):
    if _b["busena"] == "rieda" and not _b["ore"] and _b["y"] is not None: break
    eiti(0.5)
_v0 = _b["v"]
_g = {"tipas": "gniuzte", "x": _b["x"], "y": _b["y"] - _b["r"], "vx": 200.0, "vy": 50.0, "sena": None,
      "savininkas": a.seniai[0], "riba_x": (0, a.vw), "riba_y": (0, a.vh)}
a.senio_daleles.append(_g); a.senio_daleliu_zingsnis(1 / 30)
tikrinti("gniūžtė į žaisliuką: sudūžta, žaisliukas nurieda nuo smūgio", _g.get("i_seni") and _b["v"] > _v0 + 30,
         (_g.get("i_seni"), round(_v0), round(_b["v"])))
# 13.11: greita horizontali gniūžtė 25 px po žaisliuku (po lango viršumi) jo nenumuša
_g2 = {"tipas": "gniuzte", "x": _b["x"] + _b["r"], "y": _b["y"] + 25 * a.k, "vx": 900.0 * a.k, "vy": 0.0}
a.gniuzte_pataike_kitur(_g2)
tikrinti("gniūžtė: greita horizontali po žaisliuku – nepataiko", not _g2.get("i_seni"))
_e = a.valytuvai[0]
for _ in range(60):
    if _e["busena"] == "vaziuoja": break
    eiti(0.5)
_g = {"tipas": "gniuzte", "x": _e["x"], "y": _e["y"] - 5, "vx": 200.0, "vy": 50.0, "sena": None,
      "savininkas": a.seniai[0], "riba_x": (0, a.vw), "riba_y": (0, a.vh)}
_bb, a.zaisliukai = a.zaisliukai, []  # kad pirma nepataikytų į šalia riedantį žaisliuką
a.senio_daleles.append(_g); a.senio_daleliu_zingsnis(1 / 30)
a.zaisliukai = _bb
tikrinti("gniūžtė į valytuvą: sudūžta, valytuvas stabteli ir mirksi", _g.get("i_seni") and _e.get("pauze", 0) > 0
         and _e.get("mirksi_iki", 0) > sn.time.perf_counter(), (_g.get("i_seni"), _e.get("pauze")))
eiti(2)
# valytuvas privažiuoja prie senio – (tikimybe 1) sustoja, senis pamojuoja, valytuvas atsitraukia
_sv = sn.VALYT_SVEIKINASI; sn.VALYT_SVEIKINASI = 1.0
try:
    _s = a.seniai[0]
    for _ in range(80):
        if _e["busena"] == "vaziuoja" and _e["pav"][0] == "zeme" and _s.get("pav") == _e["pav"] \
                and _s["busena"] in sn.SENIO_SVEIKINASI: break
        eiti(0.5)
    _r1, _r2 = a.zemes_ruozai[_e["pav"][1]][:2]
    _d = _e["kryptis"]; _pus = sn.VALYT_PLOTIS * a.valyt_Pe / 2
    # 14.16: valytuvas – ruožo viduryje (prie krašto jis per 90 kadrų spėdavo apsisukti nepravažiavęs senio; testas
    # nepraeidavo ~1 iš 3 kartų)
    _e["x"] = (_r1 + _r2) * sn.STULPELIS / 2
    _s.update(x=_e["x"] + _d * (_pus + sn.SENIO_W * a.senio_Ps(_s) * 0.4 + 20), busena="stovi", stoveti=99.0, t=0.0,
              tikslas_x=None)
    _e.update(pauze=0.0, atgal=0, verstuvas=0.0, sveikinta={}); _mojavo = False
    for _ in range(90):
        eiti(1 / 30)
        _mojavo = _mojavo or _s["busena"] == "mojuoja"
    tikrinti("valytuvas ir senis: sustoja, senis pamojuoja, valytuvas atsitraukia", _mojavo and
             ivykiai().get("valytuvai: pasisveikino su seniu", 0) >= 1, (_mojavo, _e.get("sveikinasi"), _e["busena"]))
    # sveikinantis atsitrenkė kitas valytuvas (atgal) arba nukrito (kitas paviršius) – sveikinimas nutrūksta
    _e.update(sveikinasi=(_s, _e["t"]), pamojavo=False, atgal=0.5)
    _r = a.valyt_sveikinasi(_e, _e["kryptis"], _pus)
    _e["atgal"] = 0
    _e.update(sveikinasi=(_s, _e["t"]), pamojavo=False); _pv = _e["pav"]; _e["pav"] = ("langas", -1)
    _r2 = a.valyt_sveikinasi(_e, _e["kryptis"], _pus); _e["pav"] = _pv
    tikrinti("valytuvas ir senis: atsitrenkus kitam ar nukritus – sveikinimas nutrūksta (nestovi įstrigęs)",
             not _r and not _r2 and _e.get("sveikinasi") is None, (_r, _r2, _e.get("sveikinasi")))
    # 13.12: langas užsidarė sveikinantis – krenta ir sveikinimo nebetęsia
    _e.update(sveikinasi=(_s, _e["t"]), pamojavo=True, busena="vaziuoja")
    _vp_ = a.valyt_pavirsius; a.valyt_pavirsius = lambda e_: None
    try:
        a.valytuvu_zingsnis(1 / 30)
    finally:
        a.valyt_pavirsius = _vp_
    tikrinti("valytuvas: langui užsidarius sveikinimas nutrūksta", _e["busena"] == "krenta"
             and _e.get("sveikinasi") is None and not _e.get("pamojavo"), (_e["busena"], _e.get("sveikinasi")))
finally:
    sn.VALYT_SVEIKINASI = _sv

# 17. Žiburėliai (13.08): atskrenda, aplanko senį (jis pamojuoja), nutupia ant eglės (lemputės šviečia visos),
#     pataikius gniūžte – ištirpsta; išjungus eglutes – nėra
random.seed(18); langai.clear()
_dal = sn.ZVAIGZDELE_DALIJASI; sn.ZVAIGZDELE_DALIJASI = 0.0  # dalijimasis – atskirai (žemiau)
nustatyti(senio_kiekis=1, senio_stovi=True, egles=True, egliu_kiekis=4, egliu_lemputes=True, egliu_mirksi=True,
          ziburelu_kiekis=1); eiti(0.5)
tikrinti("žiburėliai: sukurta tiek, kiek nustatyta", len(a.ziburelai) == 1, len(a.ziburelai))
_z = a.ziburelai[0]; _z["laukti"] = 0.0
_s = a.seniai[0]
for _ in range(40):
    eiti(0.5)
    if _s.get("y") is not None and _s["busena"] in sn.SENIO_SVEIKINASI: break
eiti(0.2)
_z["planas"] = [("senis", _s), ("egle", a.egles[0])]; _z["viesnage"] = 999.0
_mojavo, _tupejo, _sviesi = False, False, False
for _ in range(1800):  # iki 60 s (nuo senio iki eglės per visą ekraną – ~20 s)
    eiti(1 / 30)
    _mojavo = _mojavo or (_s["busena"] == "mojuoja")
    if _z.get("egle") is a.egles[0]:
        _tupejo = True
        _sviesi = _sviesi or all(l_ == sn.LEMPUCIU_PILNA for l_ in a.egles[0]["mirk"]["lygiai"])
    if _tupejo and _sviesi: break
tikrinti("žiburėliai: aplanko senį – jis pamojuoja", _mojavo, (_s["busena"], _z["busena"], _z["planas"][:1]))
tikrinti("žiburėliai: nutupia ant eglės – lemputės šviečia visos", _tupejo and _sviesi, (_tupejo, _sviesi))
tikrinti("žiburėliai: piešiami (pėdsakas ir šerdis)", _z["sena"] is not None and len(_z["pedsakas"]) > 5)
_g = {"tipas": "gniuzte", "x": _z["x"], "y": _z["y"], "vx": 100.0, "vy": 0.0, "sena": None, "savininkas": _s,
      "riba_x": (0, a.vw), "riba_y": (0, a.vh)}
a.senio_daleles.append(_g); a.senio_daleliu_zingsnis(1 / 30)
tikrinti("žiburėliai: gniūžtė – ištirpsta žiežirbomis, eglė vėl mirksi", _z["busena"] == "tirpsta" and _z["ziezirbos"]
         and not a.egles[0].get("sviesi"), (_z["busena"], len(_z["ziezirbos"])))
eiti(1.5)
tikrinti("žiburėliai: ištirpęs – laukia kito karto", _z["busena"] == "nera", _z["busena"])
_zz = {"rusis": "kamuoliukas", "planas": []}; _ego = False
for _ in range(60):
    a.ziburelio_planas(_zz); _ego = _ego or any(p_[0] == "egle" for p_ in _zz["planas"])
_zz["rusis"] = "zvaigzde"; _egz = False
for _ in range(60):
    a.ziburelio_planas(_zz); _egz = _egz or any(p_[0] == "egle" for p_ in _zz["planas"])
tikrinti("žiburėliai: ant eglių tupia tik žvaigždelės (kamuoliukai – ne)", _egz and not _ego, (_egz, _ego))
_vaizdai = {tuple(sorted((dx, dy) for dx, dy, _ in sn.ziburelio_taskai("zvaigzde", t_ / 10))) for t_ in range(30)}
tikrinti("žiburėliai: žvaigždelė – kryžius „+“, spinduliai ilgėja ir trumpėja, ryškiausiu momentu – įstrižiniai",
         len(_vaizdai) >= 2 and all((3, 0) in v and (0, 3) in v and (3, 3) not in v for v in _vaizdai)
         and any((2, 2) in v for v in _vaizdai) and not all((2, 2) in v for v in _vaizdai), len(_vaizdai))
_z["laukti"] = 999.0; a.ziburelis_dabar(); eiti(0.2)
tikrinti("žiburėliai: „Žiburėliai dabar“ – atskrenda iškart", _z["busena"] == "skrenda", _z["busena"])
a.n["ziburelu_kiekis"] = 3; a.kurti_ziburelius(greitai=True)
tikrinti("žiburėliai: padidinus kiekį – nauji atskrenda per kelias sekundes", len(a.ziburelai) == 3
         and all(z_["laukti"] < 6 for z_ in a.ziburelai[1:]), [z_["laukti"] for z_ in a.ziburelai])
for z_ in a.ziburelai[1:]: z_["laukti"] = 999.0
a.ziburelis_dabar(); eiti(1.5)
tikrinti("žiburėliai: „Žiburėliai dabar“ – atskrenda visi laukiantys", all(z_["busena"] == "skrenda"
         for z_ in a.ziburelai), [z_["busena"] for z_ in a.ziburelai])
_sp = set()
for _ in range(200):
    _zz = a.ziburelai[1]; _zz.update(busena="nera", t=0.0, laukti=0.0); a.ziburelu_zingsnis(1 / 30)
    _sp.add((_zz["rusis"], _zz.get("spalva")))
tikrinti("žiburėliai: kartais atskrenda kitos spalvos kamuoliukas (žvaigždelė – visada balta)",
         {("kamuoliukas", None), ("kamuoliukas", "rausvas"), ("zvaigzde", None)} <= _sp
         and not any(r_ == "zvaigzde" and c_ for r_, c_ in _sp), _sp)
# 13.08 apžvalga: tupintis neišnyksta ore, tarpinėse vietose nesustoja, dvi žvaigždelės ant tos pačios eglės,
# griūvantis senis nemojuoja
_z1, _z2 = a.ziburelai[0], a.ziburelai[1]
for z_ in a.ziburelai[2:]: z_.update(busena="nera", t=0.0, laukti=999.0, planas=[])
for z_ in (_z1, _z2):
    z_.update(busena="skrenda", rusis="zvaigzde", spalva=None, t=0.0, viesnage=999.0, isskrenda=False, x=a.vw / 2, y=100.0,
              planas=[("egle", a.egles[0])])
_ant = set()
for _ in range(600):
    eiti(1 / 30)
    _ant.add(sum(1 for z_ in (_z1, _z2) if z_.get("egle") is a.egles[0]))
    if _z1["busena"] == "budi" and _z1.get("egle") is a.egles[0] and not any(
            t_[0] == "egle" and t_[1] is a.egles[0] for t_ in _z2["planas"]): break
    if _z2["busena"] == "budi" and _z2.get("egle") is a.egles[0] and not any(
            t_[0] == "egle" and t_[1] is a.egles[0] for t_ in _z1["planas"]): break
if _z2.get("egle") is a.egles[0]:  # 14.69: abi startuoja iš tos pačios vietos – eglę gali užimti bet kuri
    _z1, _z2 = _z2, _z1
# 14.57 (naudotojo pageidavimas): ant vienos eglės – vienas žiburėlis (anksčiau – dvi žvaigždelės, nuskrisdavo kartu)
tikrinti("žiburėliai: ant užimtos eglės antra žvaigždelė netupia – skrenda toliau",
         max(_ant) == 1 and _z2.get("egle") is not a.egles[0], (sorted(_ant), _z2["busena"]))
_z2.update(busena="skrenda", t=0.0, viesnage=999.0, isskrenda=False, planas=[("egle", a.egles[1])],
           pedsakas=[])  # 14.69: t nuo 0 – senas pėdsakas (didesni t) kitaip nebeatsinaujintų (programa t nuliuoja su pedsakas=[])
for _ in range(600):
    eiti(1 / 30)
    if _z2["busena"] == "budi" and _z2.get("egle") is a.egles[1]: break
_z1["budeti"] = 0.0; eiti(0.2)
tikrinti("žiburėliai: kitai pakilus, tupinti savo eglėje lieka, lemputės šviečia",
         _z2.get("egle") is a.egles[1] and a.egles[1].get("sviesi"), (_z1["busena"], _z2["busena"]))
_z2.update(viesnage=0.0, budeti=0.15); _xs = []; _ped = []
for _ in range(900):
    if _z2["busena"] != "nera": _ped = [p_[0] for p_ in _z2["pedsakas"]]
    eiti(1 / 30); _xs.append((_z2["busena"], _z2["x"]))
    if _z2["busena"] == "nera": break
_pask = [x_ for b_, x_ in _xs if b_ != "nera"][-1]
_suolis = max(abs(_xs[i_ + 1][1] - _xs[i_][1]) for i_ in range(len(_xs) - 2))
tikrinti("žiburėliai: baigus viešnagę tupint – pabaigia tupėti, išskrenda sklandžiai už ekrano krašto",
         _xs[0][0] == "budi" and _z2["busena"] == "nera" and not 0 < _pask < a.vw and _suolis < 15,
         (_xs[0][0], _z2["busena"], round(_pask), round(_suolis)))
tikrinti("žiburėliai: išskrendant pėdsakas nenutrūksta ekrane (dingsta tik visas už krašto)",
         _ped and all(not 0 <= x_ <= a.vw for x_ in _ped), (round(min(_ped)), round(max(_ped))) if _ped else None)
_z1.update(busena="skrenda", t=0.0, viesnage=999.0, isskrenda=False, x=50.0, y=200.0, vx=0.0, vy=0.0,
           planas=[("vieta", 400.0, 250.0), ("vieta", 800.0, 150.0), ("vieta", 1200.0, 300.0)])
_min_v = 1e9
for _ in range(900):
    eiti(1 / 30)
    if _z1["t"] > 2: _min_v = min(_min_v, math.hypot(_z1["vx"], _z1["vy"]))
    if len(_z1["planas"]) == 0 or _z1["planas"][0][1] == 1200.0 and _z1["x"] > 1100: break
tikrinti("žiburėliai: tarpinėse vietose danguje nesustoja", _z1["busena"] == "skrenda" and _min_v > 20, round(_min_v, 1))
# žvaigždelė artėdama prie eglės pasidalija į tokias pačias – jos nuskrenda ant kitų eglių (po vieną), ~20 s tupi,
# išskrenda pro viršų
sn.ZVAIGZDELE_DALIJASI = 1.0
for z_ in a.ziburelai: z_.update(busena="nera", t=0.0, laukti=999.0, planas=[])
eiti(0.5)
_z1.update(busena="skrenda", rusis="zvaigzde", spalva=None, t=0.0, viesnage=999.0, isskrenda=False, dalysis=None,
           x=a.vw / 2, y=100.0, vx=0.0, vy=0.0, planas=[("egle", a.egles[0])])
for _ in range(900):
    eiti(1 / 30)
    if a.ziburelu_vaikai: break
_vk = list(a.ziburelu_vaikai)
tikrinti("žiburėliai: viena pasidalijusi perima pėdsaką (nenutrūksta)", sum(1 for v_ in _vk if v_["pedsakas"]) >= 1)
tikrinti("žiburėliai: žvaigždelė prie eglės pasidalija į 3–4 (pati dingsta)", 3 <= len(_vk) <= 4
         or len(_vk) == len(a.egles) - 1, (len(_vk), _z1["busena"]))
tikrinti("žiburėliai: pasidalijusios – kiekviena į kitą eglę (ne tą pačią)", len({id(v_["tikslas"]) for v_ in _vk}) == len(_vk)
         and all(v_["tikslas"] is not a.egles[0] for v_ in _vk))
_tupejo, _budes = set(), {}
for _ in range(900):
    eiti(1 / 30)
    for v_ in a.ziburelu_vaikai:
        if v_["busena"] == "budi": _budes.setdefault(id(v_), v_["budeti"] + 1 / 30)  # kiek tupės (nutūpus)
        if v_["busena"] == "budi" and v_["egle"].get("sviesi"): _tupejo.add(id(v_))
    if len(_tupejo) == len(_vk): break
tikrinti("žiburėliai: pasidalijusios nutupia ant eglių – jų lemputės šviečia visos", len(_tupejo) == len(_vk), (len(_tupejo), len(_vk)))
_v = a.ziburelu_vaikai[0]; _ve = _v["egle"]
_g = {"tipas": "gniuzte", "x": _v["x"], "y": _v["y"], "vx": 100.0, "vy": 0.0, "sena": None, "savininkas": a.seniai[0],
      "riba_x": (0, a.vw), "riba_y": (0, a.vh)}
_z0z = list(a.ziburelai[0]["ziezirbos"])
a.senio_daleles.append(_g); a.senio_daleliu_zingsnis(1 / 30)
# 13.12: žiežirbos – savos (būsena „tirpsta“), ne 1-o žiburėlio (jo spalvos ir stačiakampis per visą ekraną)
tikrinti("žiburėliai: gniūžtė į pasidalijusią – ištirpsta savo žiežirbomis, jos eglė vėl mirksi",
         _v["busena"] == "tirpsta" and len(_v["ziezirbos"]) == 16 and a.ziburelai[0]["ziezirbos"] == _z0z
         and not _ve.get("sviesi"), (_v["busena"], len(_v.get("ziezirbos") or ())))
_vs = []
for _ in range(45):
    eiti(1 / 30)
    if _v in a.ziburelu_vaikai and _v.get("sena"): _vs.append(_v["sena"])
tikrinti("žiburėliai: pasidalijusios žiežirbos – savame plote, užgesusios dingsta", _v not in a.ziburelu_vaikai
         and _vs and all(r_[2] - r_[0] < 300 and r_[3] - r_[1] < 300 for r_ in _vs), _vs[:1])
tikrinti("žiburėliai: pasidalijusios tupi ~20 s", _budes and all(17 < x_ < 23 for x_ in _budes.values()),
         sorted(round(x_, 1) for x_ in _budes.values()))
for _ in range(1500):
    eiti(1 / 30)
    if not a.ziburelu_vaikai: break
tikrinti("žiburėliai: pabuvusios išskrenda pro viršų, eglės vėl mirksi", not a.ziburelu_vaikai
         and not any(e_.get("sviesi") for e_ in a.egles), len(a.ziburelu_vaikai))
sn.ZVAIGZDELE_DALIJASI = _dal
_s = a.seniai[0]; _s.update(busena="eina", griuva=0.3)
tikrinti("žiburėliai / valytuvai: griūvantis senis nemojuoja", not a.senis_gali_sveikintis(_s))
_s.update(griuva=None, busena="stovi")
a.vaikai_isnyksta()
for z_ in a.ziburelai[:2]: z_.update(busena="budi", budeti=99.0, planas=[("egle", a.egles[1])]); a.ziburelis_nutupe(z_, a.egles[1])
a.n["ziburelu_kiekis"] = 1; a.kurti_ziburelius()
tikrinti("žiburėliai: sumažinus kiekį – jei ant eglės tupi likęs, lemputės šviečia toliau",
         len(a.ziburelai) == 1 and a.egles[1].get("sviesi"))
a.n["egles"] = False; a.kurti_ziburelius()
tikrinti("žiburėliai: išjungus eglutes – nė vieno", not a.ziburelai)

# 18. Subyrėjusio senio kauburys (13.09): snygis jo neaukština, pamažu nuslūgsta iki kopų ribos (anksčiau augdavo
#     iki didžiausio aukščio – ekrano kampe, kur seniai dažnai subyra, buvo stačias kalnas)
random.seed(19); langai.clear()
nustatyti(sniego_senis=False, kiekis=400, kaupimo_greitis=300); eiti(5)
_mx = a.n["max_aukstis"] * a.k
_cs = [j for j in range(5, 80) if a.pagrindas[j] is not None][:30]
for j in _cs:  # kaip kelių subyrėjusių senių kauburys – 15 px virš kopų ribos (nuslūgsta per ~60 s)
    a.aukstis[j], a.sustumta[j] = min(_mx, _mx * a.zemes_profilis[j] + 15 * a.k), 1
a.pazymeti_zeme(_cs[0], _cs[-1] + 1)
eiti(90)
_virs = max(a.aukstis[j] - _mx * a.zemes_profilis[j] for j in _cs)
# (kopos per tą laiką pavėjui pasislenka – riba kai kur nukrenta greičiau, nei kauburys slūgsta; todėl ne iki 0)
tikrinti("kauburys: sningant per 90 s nuslūgsta link kopų ribos (snygis jo neaukština)", _virs < 7,
         (round(_virs, 1), round(_mx)))
# 19. Sniego senio išvaizda (13.09): trys kūno tonai, dviejų eilių šalikas su mazgu, pirštinės (nustatymas)
_t = sn.senio_tinklelis("stovi", 0, False, 1)
_sp = {c_ for e_ in _t for c_ in e_ if c_}
tikrinti("senis: trys kūno tonai (baltas, vidurinis, šešėlis)",
         {sn.SENIO_SPALVOS[k_] for k_ in "WVw"} <= _sp)
_tp = sn.senio_tinklelis("stovi", 0, False, 1, pirstines=True)
_sal = sn.SENIO_SALIKAI[1][:2]
_kair = [(x_, y_) for y_ in range(sn.SENIO_H) for x_ in range(6) if _tp[y_][x_] in _sal]
tikrinti("senis: su pirštinėmis – kairėje rankoje šaliko spalvų pirštinė, be jų – nėra", _kair and not any(
    _t[y_][x_] in _sal for y_ in range(sn.SENIO_H) for x_ in range(6)), len(_kair))
tikrinti("senis: pirštinių langeliai užpiešiami kiekvienam seniui savo spalvomis",
         len(sn.senio_pirstiniu_langeliai("stovi", 0, False)) >= 4)
tikrinti("senis: pirštinės pagal nutylėjimą išjungtos", sn.NUMATYTI["senio_pirstines"] is False)
nustatyti(senio_kiekis=2, senio_stovi=False, senio_pirstines=False); eiti(1)
a.kint["senio_stovi"].set(True); a.pakeista("senio_stovi")
tikrinti("senis: įjungus „Tik stovi vietoje“ – įjungiamos ir pirštinės", a.n["senio_pirstines"]
         and a.kint["senio_pirstines"].get())
nustatyti(senio_kiekis=2, senio_stovi=True, senio_pirstines=True); eiti(3)
_v1 = dict(a.__dict__.get("_senio_vaizdai") or {})
a.n["senio_pirstines"] = False; eiti(0.5)
_v2 = a.__dict__.get("_senio_vaizdai") or {}
tikrinti("senis: išjungus pirštines – vaizdas perpiešiamas", any(_v1.get(k_, (None,))[0] != v_[0] for k_, v_ in _v2.items()))
# 20. Senis dreba iš šalčio (13.10): sustojęs kartais, stipriai pučiant – dažnai; garas, galva virpa, po to – toliau
random.seed(21)
_k0 = sum(sn.senio_pauze(0.0) == "dreba" for _ in range(2000))
_k1 = sum(sn.senio_pauze(7.0) == "dreba" for _ in range(2000))
tikrinti("dreba: ramiu oru – retai, stipriai pučiant – dažnai", 20 < _k0 < 200 and _k1 > 3 * _k0, (_k0, _k1))
langai.clear()
nustatyti(senio_kiekis=1, senio_stovi=False); eiti(3)
_s = a.seniai[0]
for _ in range(60):
    if _s["busena"] in sn.SENIO_ANT_PAVIRSIAUS and _s.get("y") is not None and _s.get("pav"): break
    eiti(0.5)
_s.update(busena="dreba", t=0.0, sniegas=0.8); _d0 = len(a.valyt_daleles); _kadrai = set(); _dmax = _d0
for _ in range(int(sn.SENIO_DREBA_TRUKME * 30) - 3):
    eiti(1 / 30); _kadrai.add(sn.SENIO_KADRAI[a.senio_kadras(_s) % len(sn.SENIO_KADRAI)])
    _dmax = max(_dmax, len(a.valyt_daleles))
# 13.11: garas kyla (nekrenta kaip sniegas) ir pučiamas į tą pusę, kur senis žiūri
_s2 = dict(_s, t=sn.SENIO_DREBA_GARAS[0] + 0.01)
_n0 = len(a.valyt_daleles); a.senis_dreba(_s2, a.senio_Ps(_s), 0.02)
_gar = [d_ for d_ in a.valyt_daleles[_n0:] if d_.get("garas")]
_y0 = [d_["y"] for d_ in _gar]
for _ in range(10): a.valyt_daleliu_zingsnis(1 / 30)
tikrinti("dreba: garas kyla ir pučiamas į priekį", _gar and all(d_["y"] < y_ for d_, y_ in zip(_gar, _y0))
         and all(d_["vx"] * _s["kryptis"] > 0 for d_ in _gar), [(round(d_["vx"]), round(d_["vy"])) for d_ in _gar])
tikrinti("dreba: galva virpa (abu kadrai), iš burnos – garas, nubyra sniego",
         {("dreba", 0), ("dreba", 1)} <= {(p_.replace(sn.SENIO_BE_SLUOTOS, ""), k_) for p_, k_ in _kadrai}
         and _dmax > _d0 and _s["sniegas"] < 0.8, (_kadrai, _dmax - _d0))
eiti(0.5)
tikrinti("dreba: po to – toliau eina ar stovi", _s["busena"] != "dreba", _s["busena"])
# 21. Įjungus „Tik stovi vietoje“ (13.10): metantys ir šaunantys nebetęsia, pataikyti – nebeatsako
langai.clear()
nustatyti(senio_kiekis=2, senio_stovi=False); eiti(3)
for _ in range(60):
    if all(s_["busena"] in sn.SENIO_ANT_PAVIRSIAUS and s_.get("y") is not None for s_ in a.seniai): break
    eiti(0.5)
a.seniai[0].update(busena="meta", t=0.0, suviai=0, jega=None, pasemta=False)
a.seniai[1].update(busena="eina", iki_pauzes=0.05)
a.kint["senio_stovi"].set(True); a.pakeista("senio_stovi")
_mesta = []
for _ in range(90):
    eiti(1 / 30); _mesta += [s_["busena"] for s_ in a.seniai if s_["busena"] in ("meta", "sauna")]
tikrinti("stovi vietoje: įjungus – nebemeta ir nešaudo", not _mesta, _mesta[:3])
_o, _m = a.seniai
_g = {"tipas": "gniuzte", "x": _o["x"], "y": _o["y"] - 20, "vx": 50.0, "vy": 0.0, "sena": None, "savininkas": _m,
      "riba_x": (0, a.vw), "riba_y": (0, a.vh)}
a.senio_daleles.append(_g); a.senio_daleliu_zingsnis(1 / 30)
tikrinti("stovi vietoje: pataikytas – susiūbuoja, bet neatsako", _g.get("i_seni") and _o.get("atsakyti") is None,
         (_g.get("i_seni"), _o["busena"]))
a.kint["senio_stovi"].set(False); a.pakeista("senio_stovi")
# 23. (13.12, audito pastaba – nepasitvirtino: atideti("saugoti") žymę perskaičiuoja iškart) Įjungus „Tik stovi
#     vietoje“ (pirštinės įsijungia pačios) paruoštuko žymė – iškart, ne po išsaugojimo
nustatyti(senio_stovi=False, senio_pirstines=False); eiti(0.2)
_ap, _zym = a.atnaujinti_paruostukus, []
a.atnaujinti_paruostukus = lambda: _zym.append(a.n["senio_pirstines"])
try:
    a.kint["senio_stovi"].set(True); a.pakeista("senio_stovi")
finally:
    a.atnaujinti_paruostukus = _ap
tikrinti("paruoštukai: žymė perskaičiuojama ir įsijungus pirštinėms", _zym and _zym[-1] is True, _zym)
a.kint["senio_stovi"].set(False); a.pakeista("senio_stovi")
# (13.12, audito pastaba – nepasitvirtino) griūvantis ant ledo, įjungus „Tik stovi vietoje“, vėliau nebegriūva
nustatyti(senio_kiekis=1, senio_stovi=False); eiti(2)
_s = a.seniai[0]
for _ in range(60):
    if _s["busena"] in sn.SENIO_ANT_PAVIRSIAUS and _s.get("y") is not None: break
    eiti(0.5)
_s.update(busena="eina", griuva=0.3, plumpt=True, slysta=20.0, griuti_po=None)
a.kint["senio_stovi"].set(True); a.pakeista("senio_stovi"); eiti(0.5)
a.kint["senio_stovi"].set(False); a.pakeista("senio_stovi")
_gr = []
for _ in range(60):
    eiti(1 / 30); _gr.append(_s.get("griuva"))
tikrinti("stovi vietoje: griuvimas nutrauktas – vėliau nebegriūva", all(g_ is None for g_ in _gr), _gr[:3])
# 24. Antrojo audito pataisos (13.12)
import tempfile as _tf2
_d = sn.Path(_tf2.mkdtemp()); _b = _d / "n.json"; _b.write_text("senas", encoding="utf-8")
sn.atomiskai_irasyti(_b, "naujas")
_ok1 = _b.read_text(encoding="utf-8") == "naujas" and sorted(p_.name for p_ in _d.iterdir()) == ["n.json"]
_rp = sn.Path.replace
def _blogas(self_, t_): raise PermissionError("užimta")
sn.Path.replace = _blogas
try:
    sn.atomiskai_irasyti(_b, "trečias")
    _ok2 = False
except PermissionError:
    _ok2 = _b.read_text(encoding="utf-8") == "naujas" and sorted(p_.name for p_ in _d.iterdir()) == ["n.json"]
finally:
    sn.Path.replace = _rp
tikrinti("įrašymas atomiškas: nepavykus – senoji byla sveika, laikinų neliko", _ok1 and _ok2, (_ok1, _ok2))
tikrinti("rašymo teisė tikrinama atveriant (ne os.access)", sn.bylai_galima_rasyti(_b))
sn._PROCESU_VARDAI[424242] = ("senas.exe", sn.time.monotonic() - sn.PROCESO_VARDO_TRUKME - 1)
tikrinti("proceso vardas: pasenęs (PID galėjo atitekti kitam) – nustatomas iš naujo", sn.proceso_vardas(424242) != "senas.exe")
_rod, _bai, _kv = a.rodyti_nustatymus, a.baigti, []
a.rodyti_nustatymus = lambda: _kv.append("rodyti"); a.baigti = lambda: _kv.append("baigti")
try:
    a.deklo_ivykiai[:] = [sn.WM_LBUTTONUP]; a.meniu_komandos[:] = [1, 3, 2]
    a.tikrinti_deklo_ivykius()
finally:
    a.rodyti_nustatymus, a.baigti = _rod, _bai
tikrinti("dėklas: pasirinkus „Išjungti“ kiti likę veiksmai nevykdomi", _kv == ["baigti"] and not a.meniu_komandos, _kv)
nustatyti(senio_kiekis=0, sniego_senis=False); eiti(0.2)
_S = sn.STULPELIS
_st = {"l": 0, "r": 60 * _S, "t": 500, "h": [0.0] * 60, "matomi": [(0, 20), (40, 60)], "nesvarus": True, "sust": None}
a.langai[-77] = _st
try:
    a.senio_kauburys({"pav": ("langas", -77), "x": 20.5 * _S}, 3.0)
finally:
    a.langai.pop(-77, None)
tikrinti("kauburys ant lango – tik matomuose stulpeliuose (uždengtuose sniegas lieka 0)",
         any(_st["h"][:20]) and not any(_st["h"][20:40]), [round(x_) for x_ in _st["h"][14:26]])
class _Nepavyksta(sn.Sniegas):
    def _kurti(self, root, sumazinta):
        self.root = root; raise RuntimeError("bandymas")
    def atlaisvinti_isteklius(self):
        _atl.append(True)
_atl = []
try:
    _Nepavyksta(root, False); _klaida = None
except RuntimeError as e_:
    _klaida = e_
tikrinti("nepavykus paleisti – ištekliai atlaisvinami, klaida keliama toliau", _atl and _klaida is not None, (_atl, _klaida))
# 25. (13.12) Atsirasdami ore senis ir valytuvas – su sniego pūstelėjimu (nebe iš niekur)
nustatyti(senio_kiekis=1, valytuvai=True, valytuvu_kiekis=1); eiti(0.5)
_s = a.seniai[0]; _n0 = len(a.valyt_daleles)
_s.update(busena="nera", laukti=0.0, t=1.0); a.senio_atsirasti(_s)
_ps = [d_ for d_ in a.valyt_daleles[_n0:] if "d" in d_]
_e = a.valytuvai[0]; _n1 = len(a.valyt_daleles)
_e.update(busena="nera"); a.valyt_atsirasti(_e)
_pv = [d_ for d_ in a.valyt_daleles[_n1:] if "dyd" in d_]
tikrinti("atsirandant ore – sniego pūstelėjimas (senio – jo gylyje, valytuvo – priekyje)",
         _s["busena"] != "krenta" or (len(_ps) == sn.ATSIRADIMO_GUMULELIAI[True] and all(abs(d_["y"] - _s["y"]) < 200 for d_ in _ps)),
         (_s["busena"], len(_ps)))
tikrinti("atsiradęs ore pradžioje krenta lėtai (matosi pūstelėjimas)", _s.get("letai") and _e.get("letai"),
         (_s.get("letai"), _e.get("letai")))
tikrinti("valytuvas atsirasdamas – taip pat", _e["busena"] != "krenta" or len(_pv) == sn.ATSIRADIMO_GUMULELIAI[False],
         (_e["busena"], len(_pv)))
eiti(0.5)
_liko = [d_ for d_ in _ps + _pv if d_ in a.valyt_daleles]
tikrinti("pūstelėjimas matomas ~1 s (po 0,5 s – dar ore, netoli atsiradimo vietos)", len(_liko) >= len(_ps + _pv) * 0.8
         and all(abs(d_["vy"]) < 80 * a.k for d_ in _liko), len(_liko))
eiti(1)
tikrinti("pūstelėjimas trumpas (< 1,5 s)", not any(d_ in a.valyt_daleles for d_ in _ps + _pv))
# 22. Šaliko storis (13.11): išjungus – plonas, juostos perpiešiamos; atkūrus numatytuosius – vėl storas
nustatyti(senio_kiekis=2); eiti(1)
tikrinti("šalikas: pagal nutylėjimą storas", sn.NUMATYTI["senio_storas_salikas"] is True and sn.SENIO_SALIKAS_STORAS[0]
         and all(sp.get("storas") for sp in a.senio_juostos.values()))
# juostos – iškart (ne po atidėjimo): kitaip kol kas senos juostos su naujais užpiešimais (13.11 klaida – kito
# storio šaliko eilė 1-o senio spalvų); greitai spaudinėjant – vis tiek sutampa
_nesutapo = []
for _k in range(5):
    a.kint["senio_storas_salikas"].set(_k % 2 == 0); a.pakeista("senio_storas_salikas")
    if any(sp.get("storas") != sn.SENIO_SALIKAS_STORAS[0] for sp in a.senio_juostos.values()) \
            or sn.SENIO_SALIKAS_STORAS[0] != a.n["senio_storas_salikas"]:
        _nesutapo.append(_k)
    eiti(1 / 30)
a.kint["senio_storas_salikas"].set(False); a.pakeista("senio_storas_salikas")
tikrinti("šalikas: juostos perpiešiamos iškart (spaudinėjant – sutampa)", not _nesutapo, _nesutapo)
eiti(0.5)
tikrinti("šalikas: išjungus – plonas, juostos naujos", not sn.SENIO_SALIKAS_STORAS[0]
         and all(sp.get("storas") is False for sp in a.senio_juostos.values()))
nustatyti(senio_kiekis=2); eiti(0.5)
tikrinti("šalikas: numatytieji – vėl storas", sn.SENIO_SALIKAS_STORAS[0]
         and all(sp.get("storas") for sp in a.senio_juostos.values()))
tikrinti("programos klaidų nebuvo", not ZK and not KLAIDOS, (ZK + KLAIDOS)[:1])
print(f"{sum(REZ)}/{len(REZ)}")
