"""13.21 šešto audito (fizika, kadrų dažnis) bandymai (audito5_testas.py): visa programa su netikru Windows API ir tikru Tk (Xvfb)."""
from tkinter import messagebox
import json, math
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



print("1. Krentantis bumbuliukas ant gulinčio atšoka ir nuslysta")
blogi = []
for dx in (0.0, 0.5, 3.0):
    o_ = {"x": 500.0 + dx, "y": 590.0, "r": 10.0, "v": 0.0, "vy": 200.0, "ore": True, "kryptis": 1}
    g_ = {"x": 500.0, "y": 600.0, "r": 10.0, "v": 0.0, "vy": 0.0, "ore": False, "kryptis": 1}
    sn.bumbulu_smugis(o_, g_, 1.0)
    persidengia = 20 - math.hypot(g_["x"] - o_["x"], (g_["y"] - 10) - (o_["y"] - 10))
    if not (o_["vy"] < -100 and g_["vy"] == 0.0 and persidengia < 0.01 and abs(o_["v"]) > 5):
        blogi.append((dx, round(o_["vy"]), round(persidengia, 2), round(o_["v"])))
tikrinti("atšoka aukštyn, atskirti, nuslysta į šoną, gulintis vy nekinta", not blogi, blogi)
o_ = {"x": 500.0, "y": 600.0, "r": 10.0, "v": 60.0, "vy": 0.0, "ore": False, "kryptis": 1}
g_ = {"x": 515.0, "y": 600.0, "r": 10.0, "v": -60.0, "vy": 0.0, "ore": False, "kryptis": -1}
sn.bumbulu_smugis(o_, g_, 1.0)
tikrinti("abu ant žemės – kaip anksčiau (atšoka, atskiriami per pusę)", o_["v"] < 0 < g_["v"] and abs(o_["x"] - 497.5) < 0.01
         and o_["vy"] == 0.0, (o_["v"], g_["v"], o_["x"]))

blogi = []  # 13.22: įstrižas smūgis energijos neprideda
for kampas in range(5, 90, 5):
    nx_, ny_ = math.cos(math.radians(kampas)), math.sin(math.radians(kampas))
    for vx_, vy_ in ((300.0, 0.0), (0.0, 200.0), (200.0, 150.0)):
        o_ = {"x": 500.0, "y": 600.0, "r": 10.0, "v": vx_, "vy": vy_, "ore": True, "kryptis": 1}
        g_ = {"x": 500.0 + 19.9 * nx_, "y": 600.0 + 19.9 * ny_, "r": 10.0, "v": 0.0, "vy": 0.0, "ore": False, "kryptis": 1}
        ke0 = vx_ ** 2 + vy_ ** 2
        sn.bumbulu_smugis(o_, g_, 0.0)  # k = 0 – be šoninio postūmio (jis prideda greičio tyčia)
        ke1 = o_["v"] ** 2 + o_["vy"] ** 2 + g_["v"] ** 2
        if ke1 > ke0 * 1.0001: blogi.append((kampas, vx_, vy_, round(ke1 / ke0, 3)))
tikrinti("įstrižas smūgis ore ↔ ant žemės – energija nedidėja", not blogi, blogi[:4])

print("2. Vėjui kertant nulį juostos nepersiverčia")
a.vejo_ist = None; a._vejo_w = None
t_ = 100.0; suoliai = []; pries = None
for i in range(150):
    t_ += 1 / 30
    a.vejas = 5.0 - i * 0.1  # nuo +5 iki −10 per 5 s
    j = a.vejo_juostos(t_)
    if pries: suoliai.append(max(abs(x - y) for x, y in zip(j, pries)))
    pries = j
tikrinti("per kadrą juosta pakinta tik pamažu (< 6 px/s)", max(suoliai) < 6, round(max(suoliai), 2))
tikrinti("galiausiai kryptis – nauja", a._vejo_w == 0.0, a._vejo_w)

print("3. Be snaigių stovintys seniai nusivalo")
random.seed(3); langai.clear(); nustatyti(sniego_senis=True, senio_kiekis=1, senio_stovi=True, sniegas_ant_senio=True)
eiti(3)
s1 = a.seniai[0]; s1["sniegas"] = 0.8
a.perjungti_sniega(); eiti(0.5)
tikrinti("sniego ant senio nebeliko", s1.get("sniegas", 0) == 0.0, s1.get("sniegas"))
a.perjungti_sniega(); eiti(0.2)

print("4. Žuvytės posūkis nepriklauso nuo kadrų dažnio")
src = open(sys.argv[1], encoding="utf-8").read()
rms = {}  # 13.53 (iš „Gemini“ testų): tikra žuvytė (Fejerverkai.zingsnis), ne teksto paieška
for dt_ in (1 / 30, 1 / 120):
    kampai = []
    for s_ in range(250):
        fj = sn.Fejerverkai(1.0, 2, rnd=random.Random(1000 + s_))
        g = sn.FjGrupe()
        p = sn.Kibirkstis(500.0, 500.0, 100.0, 0.0, 5.0, sn.FJ_PALETES["sidabrinė"], oras=0.0, trauka=0.0, zuvis=True)
        g.dalys.append(p); fj.grupes.append(g)
        ang = 0.0
        for _ in range(int(1.2 / dt_)):
            a0 = math.atan2(p.vy, p.vx)
            fj.zingsnis(dt_)
            da = (math.atan2(p.vy, p.vx) - a0 + math.pi) % (2 * math.pi) - math.pi
            ang += da
        kampai.append(ang)
    rms[dt_] = math.sqrt(sum(x * x for x in kampai) / len(kampai))
tikrinti("30 ir 120 kadrų/s – panašus tikros žuvytės vingiavimas (±20 %)",
         rms[1 / 120] > 0 and abs(rms[1 / 30] / rms[1 / 120] - 1) < 0.20,
         {round(1 / k): round(v, 3) for k, v in rms.items()})

print("5. Krūvų slinkimas ir trupiniai – pagal laiką")
nustatyti(valytuvai=True, valytuvu_kiekis=1); eiti(0.5)
a.valytuvai.clear()
def siena(kryptis):
    kel = a.kelias; kel[:] = [0.0] * len(kel); ribos = a.kelio_ribos()
    c0 = len(kel) // 2
    for c in range(c0 - 20, c0 + 20):
        if (c >= c0) == (kryptis > 0): kel[c] = 30.0 + ribos[c]
    a.ramus_kelias = None; a.kelio_slinkimo_laikas = 0.0; a.kelio_tirpimo_laikas = -1e9  # be tirpimo
    a.kelio_slinkimo_atgal = False
    return kel, c0
kel, c0 = siena(1); pradzia = list(kel)
a.kelio_slinkimas(1 / 120)
tikrinti("120 kadrų/s: po 1 kadro dar neslenka", kel == pradzia)
for _ in range(3): a.kelio_slinkimas(1 / 120)
po120 = list(kel)
siena(1); a.kelio_slinkimas(1 / 30)
tikrinti("4 kadrai × 1/120 s = 1 kadras × 1/30 s", po120 == list(kel))
skirt = []
# 14.22: abiem kryptims – vienoda (plokščia) kelio riba ir veidrodinė perėjų tvarka; kitaip skirtumą lėmė atsitiktinis
# kauburiukų profilis ar eglės kamieno duobutė prie c0 (naudotojo kompiuteryje [20, 17]), ne slinkimas
_kr_o = a.kelio_ribos
_rb = [a.kelio_maks()] * len(a.kelias)
a.kelio_ribos = lambda: _rb
for kr in (1, -1):
    kel, c0 = siena(kr)
    a.kelio_slinkimo_atgal = kr < 0
    for _ in range(6): a.kelio_slinkimas(1 / 30)
    paveikta = [c for c in range(len(kel)) if abs(kel[c] - (30.0 + a.kelio_ribos()[c] if (c >= c0) == (kr > 0) and c0 - 20 <= c < c0 + 20 else 0.0)) > 0.5]
    skirt.append(len(paveikta))
a.kelio_ribos = _kr_o
tikrinti("šlaitai į abi puses nuslenka panašiai", abs(skirt[0] - skirt[1]) <= 2, skirt)
kel[:] = [0.0] * len(kel); a.kelio_slinkimas(0.1)
for dt_, n_ in ((1 / 30, 300), (1 / 120, 1200)):
    e_, kiek_ = {}, 0
    for _ in range(n_):
        laikas[0] += dt_
        a.valyt_daleles.clear(); a.valyt_pilti(500.0, 800.0, 0.0, 1, 10, e_)
        kiek_ += sum(1 for d in a.valyt_daleles if d.get("oras"))
    rms[dt_] = kiek_
tikrinti("trupinių per 10 s – panašiai (30 ir 120 kadrų/s)", 60 < rms[1 / 30] < 140 and 60 < rms[1 / 120] < 140, rms)
a.valyt_daleles.clear()

print("6. Pasidalijusi žvaigždelė ant eglės pulsuoja ramiai")
_zt0 = sn.ziburelio_taskai; _zt_kv = []  # 13.53 (iš „Gemini“ testų): elgsena, ne teksto paieška
def _zt_w(*x, **k):
    _zt_kv.append((x[0], k.get("ramiai", False)))
    return _zt0(*x, **k)
sn.ziburelio_taskai = _zt_w
_zv0, _z0 = list(a.ziburelu_vaikai), list(a.ziburelai)
try:
    a.ziburelai = [{"busena": "nera", "rusis": "zvaigzde", "t": 0.0, "pedsakas": [], "ziezirbos": [], "sena": None}]
    a.ziburelu_vaikai = [{"busena": "budi", "x": 400.0, "y": 400.0, "t": 1.0, "pedsakas": [], "sena": None},
                         {"busena": "skrenda", "x": 500.0, "y": 400.0, "t": 1.0, "pedsakas": [], "sena": None}]
    a.piesti_ziburelius([], True)
finally:
    sn.ziburelio_taskai = _zt0; a.ziburelu_vaikai = _zv0; a.ziburelai = _z0
tikrinti("ramiai – nutūpusioms, skrendančioms – ne",
         ("zvaigzde", True) in _zt_kv and ("zvaigzde", False) in _zt_kv, _zt_kv)

print("7. Gniūžtė – ne per nugarą; pataikymas pagal kadro laiką")
s_ = {"busena": "meta", "t": 0.0, "x": 500.0, "y": 800.0, "kryptis": 1}
tk = [(700.0, 800.0)]; dl = []
sn.senio_veiksmo_eiga(s_, lambda l: (s_["x"] + 10 * s_["kryptis"], 780.0), 1.0, 2000, 1000, dl, taikinys=lambda: tk[0])
tikrinti("pradžioje atsisuka į taikinį", s_["kryptis"] == 1)
tk[0] = (300.0, 800.0); s_["t"] = sn.SEMIMAS + 1.0; s_["pasemta"] = True
sn.senio_veiksmo_eiga(s_, lambda l: (s_["x"] + 10 * s_["kryptis"], 780.0), 1.0, 2000, 1000, dl, taikinys=lambda: tk[0])
tikrinti("taikinys perėjo – meta atsisukęs į jį", dl and s_["kryptis"] == -1 and dl[0]["vx"] < 0 and dl[0]["x"] < 500,
         (s_["kryptis"], dl[0]["x"] if dl else None))
nustatyti(bumbulai=True, bumbulu_kiekis=1, bumbulu_juda=True); eiti(0.5)
b_ = a.bumbulai[0]; b_.update(busena="rieda", x=800.0, y=900.0, ore=False)
dd = {"tipas": "gniuzte", "x": 800.0 - b_["r"] - 2 * a.k - 15, "y": 895.0, "vx": 600.0, "vy": 0.0}
a.gniuzte_pataike_kitur(dd, 1 / 120)
tikrinti("120 kadrų/s – per 15 px nuo bumbuliuko dar nesudūžta", not dd.get("i_seni"))
a.gniuzte_pataike_kitur(dd, 1 / 30)
tikrinti("30 kadrų/s – sudūžta (kaip anksčiau)", dd.get("i_seni"))
dd = {"tipas": "gniuzte", "x": 800.0 + b_["r"] + 2 * a.k + 5, "y": 895.0, "vx": 600.0, "vy": 0.0}
a.gniuzte_pataike_kitur(dd, 1 / 30)
tikrinti("(13.22) jau praskridusi bumbuliuką – nesudūžta", not dd.get("i_seni"))
random.seed(7); nustatyti(sniego_senis=True, senio_kiekis=2, senio_dydis=1, senio_stovi=True); eiti(4)
s1, s2 = a.seniai
while not all(o["busena"] in sn.SENIO_ANT_PAVIRSIAUS for o in a.seniai): eiti(0.3)
Po = a.senio_Ps(s2); w_ = sn.SENIO_W * Po * 0.3
dd = {"tipas": "gniuzte", "x": s2["x"] - w_ - 3, "y": s2["y"] - sn.SENIO_H * Po * 0.4, "vx": 720.0, "vy": 0.0,
      "savininkas": s1, "sena": None, "riba_x": a.vw, "riba_y": a.vh}
a.senio_daleles.append(dd); a.senio_daleliu_zingsnis(1 / 30)
tikrinti("greita gniūžtė nepraskrieja kiaurai mažo senio", dd.get("i_seni") and s2["busena"] == "nukrenta", s2["busena"])
eiti(1)

print("8. Krentantis senis nepraleidžia žemesnio lango")
random.seed(8); langai.clear(); langai.update({1: [300, 400, 1500, 450, False], 2: [300, 600, 1500, 1000, False]})
nustatyti(sniego_senis=True, senio_kiekis=1, kaupti_languose=False); eiti(2)
hv, stv = langas(400); ha, sta = langas(600)
s1 = a.seniai[0]
tikra = a.senio_atrama
a.senio_atrama = lambda s_, x: None if s_.get("pav") == ("langas", hv) else tikra(s_, x)
try:
    s1.update(busena="krenta", x=900.0, y=stv["t"] - 5, vy=8000.0, vx=0.0, pav=None, st=None, letai=None, kampas=0.0, w=0.0)
    a.senio_kristi(s1, 1 / 30)
finally:
    del a.senio_atrama
tikrinti("nusileido ant žemesnio lango", s1["pav"] == ("langas", ha) and s1["busena"] == "nukrenta", (s1["pav"], s1["busena"]))
eiti(1); langai.clear(); eiti(0.5)

print("9. (13.23) Snaigių sukimasis ir atsiradimas")
src = open(sys.argv[1], encoding="utf-8").read()
_, _, forma = sn.TIPAI[11]
tikrinti("Dvylikašakės simetrija – 6 (60°)", forma[1] == 6 and abs(sn.TIPU_PERIODAI[11] - 60) < 1e-9)
def skirtumas(kampas):
    p0, p1 = sn.formos_taskai("kontura", forma, 10.0), sn.formos_taskai("kontura", forma, 10.0, math.radians(kampas))
    t0 = {(round(p0[i], 3) + 0.0, round(p0[i + 1], 3) + 0.0) for i in range(0, len(p0), 2)}
    t1 = {(round(p1[i], 3) + 0.0, round(p1[i + 1], 3) + 0.0) for i in range(0, len(p1), 2)}
    return len(t0 ^ t1)
tikrinti("pasukta 60° sutampa, 30° – ne", skirtumas(60) == 0 and skirtumas(30) > 0, (skirtumas(60), skirtumas(30)))
tikrinti("pixel art Žvaigždinė plokštelė sukasi", 10 in sn.PIKS_SNAIGES_PASUKTOS and sn.PIKS_SUKIMO_ZINGSNIS[10] == 30.0
         and sn.PIKS_SNAIGES_PASUKTOS[10] != sn.PIKS_SNAIGES[10])
neapvalios = [i for i, r in enumerate(sn.PIKS_SNAIGES) if i >= 3 and sn.transponuoti(r) != r]
tikrinti("sukasi visos neapvalios", all(i in sn.PIKS_SNAIGES_PASUKTOS for i in neapvalios), neapvalios)
# 13.53 (iš „Gemini“ testų): plasnojimas – elgsena: pasviręs kristalas (didelis |sfz|) krenta lėčiau nei tiesus
# (AlfaSniegas q ≥ 1 – alfa_testas.py)
nustatyti(snaiges=True, vejas_ijungtas=False, gusiai=0, svyravimas=100, plasnojimas=100); eiti(0.2)
_kr = next(f_ for f_ in a.snaiges if f_[sn.STASKAI] is not None)
_saug = list(a.snaiges)
try:
    _f0, _f1 = list(_kr), list(_kr)
    _f0[sn.SX] = _f1[sn.SX] = 500.0; _f0[sn.SY] = _f1[sn.SY] = 200.0
    _f0[sn.SDAZN] = _f1[sn.SDAZN] = 0.0; _f0[sn.SFAZE] = 0.0; _f1[sn.SFAZE] = math.pi / 2  # sfz≈0 vs sfz didelis
    a.snaiges = [_f0, _f1]; a.zingsnis(1 / 30, 0.0)
    tikrinti("plasnojimas – pasvirę kristalai krenta lėčiau", (_f1[sn.SY] - 200.0) < (_f0[sn.SY] - 200.0),
             (round(_f0[sn.SY] - 200.0, 3), round(_f1[sn.SY] - 200.0, 3)))
finally:
    a.snaiges = _saug
nustatyti(snaiges=True); eiti(0.3)
f = list(a.snaiges[0]); f[sn.SDYDIS] = 25
a.vejas = 0.0
ys = []
for _ in range(200):
    a.i_virsu(f, 0.0, 1.0); ys.append(f[sn.SY])
tikrinti("be vėjo – iš viršaus, visa už krašto (pagal dydį)", max(ys) <= -27 and min(ys) >= -30 * a.k - 27, (min(ys), max(ys)))
a.vejas = 8.0; vpx = a.vejas * 12 * a.k
sonai, apacioj = 0, 0
for _ in range(3000):
    a.i_virsu(f, vpx, 1.0)
    if f[sn.SX] < 0:
        sonai += 1
        if f[sn.SY] > a.min_pagrindas * 0.8: apacioj += 1
tikrinti("iš šono – ir apatiniame 20 % aukščio", sonai and apacioj > 0, (sonai, apacioj))
lėta, greita = list(f), list(f)
lėta[sn.SVY], greita[sn.SVY] = 15 * a.k, 50 * a.k
def sonu_dalis(ff):
    n_ = 0
    for _ in range(4000):
        a.i_virsu(ff, vpx, 1.0); n_ += ff[sn.SX] < 0
    return n_ / 4000
tikrinti("lėta snaigė dažniau atskrenda iš šono nei greita", sonu_dalis(lėta) > sonu_dalis(greita) * 1.3)
a.vejas = 0.0

print("10. (13.24) Glotnių snaigių piešinių lapai: eilės pagal dydį, kartos")
import ctypes as _ct
A = sn.AlfaSniegas()
buferiai = []
def naujas(L):
    b = _ct.create_string_buffer(L * L * 4); buferiai.append(b)
    lap = {"dc": 10000 + len(buferiai), "bmp": 0, "bits": _ct.addressof(b), "gp": None, "dydis": L, "x": 0, "y": 0, "eil": 0}
    A.lapai.append(lap); return lap
A.naujas_lapas = naujas; A.naikinti_lapus = lambda lapai: None
random.seed(10)
dydziai = [random.choice((40, 56, 72, 96, 120, 136)) for _ in range(900)]
uzimta, blogi = {}, []
for b in dydziai:
    lap, x, y = A.vieta(b)
    if x + b > 1024 or y + b > 1024: blogi.append(("už lapo", b, x, y))
    for (dc, x2, y2, b2) in uzimta.get(lap["dc"], ()):
        if x < x2 + b2 and x2 < x + b and y < y2 + b2 and y2 < y + b: blogi.append(("persidengia", b, x, y)); break
    uzimta.setdefault(lap["dc"], []).append((lap["dc"], x, y, b))
    if len(A.seni_lapai): break
tikrinti("blokai lapuose nepersidengia ir telpa", not blogi, blogi[:3])
plotas = sum(b * b for b in dydziai) / 1024 ** 2
tikrinti("pakavimas tankus (lapų ≤ plotas × 1,15 + dydžių skaičius)", len(A.lapai) <= plotas * 1.15 + 6 or A.seni_lapai,
         (len(A.lapai), round(plotas, 2)))
A.isvalyti_kesa(); buferiai.clear()
# pilnas lapas → nauja karta; prireikęs piešinys perkeliamas (baitai tie patys)
lap, x, y = A.vieta(sn.alfa_fazes(30) * 30)  # 13.25: 30 px – 3 padėtys
for eil in range(90):
    _ct.memmove(lap["bits"] + ((y + eil) * 1024 + x) * 4, bytes((eil * 7 + j) % 256 for j in range(360)), 360)
raktas = (11, 5, 3); A.kesas[raktas] = (lap["dc"], x, y, 30, 17)
while not A.seni_lapai: A.vieta(136)
tikrinti("prisipildžius – senoji karta, naujoji tuščia", raktas in A.seni_kesas and raktas not in A.kesas and len(A.lapai) <= 1)
nv = A.perkelti(raktas, A.seni_kesas[raktas])
nl = next(l_ for l_ in A.lapai if l_["dc"] == nv[0])
gerai = all(_ct.string_at(nl["bits"] + ((nv[2] + eil) * 1024 + nv[1]) * 4, 360) == bytes((eil * 7 + j) % 256 for j in range(360))
            for eil in range(90))
tikrinti("perkeltas piešinys – toks pat, naujoje kartoje", gerai and A.kesas.get(raktas) == nv and nv[3:] == (30, 17))
senas_v = A.seni_kesas[raktas]
while A.vieta(90, gali_valyti=False) is not None: pass  # tokio pat dydžio – kad neliktų vietos ir jo eilėje
kartos = A.d_kartos
tikrinti("naujoji karta pilna – perkelti grąžina senąjį (nevalo)", A.perkelti(raktas, senas_v) == senas_v
         and len(A.lapai) == sn.ALFA_MAKS_LAPU and A.d_kartos == kartos and A.seni_kesas.get(raktas) == senas_v)
tikrinti("13.25: padėčių tarp taškų – pagal dydį (blokas ≤ 128 px)", [sn.alfa_fazes(w) for w in (14, 24, 25, 32, 33, 64, 65, 200)]
         == [4, 4, 3, 3, 2, 2, 1, 1] and max(sn.alfa_fazes(w) * w for w in range(8, 129)) <= 128)
tikrinti("13.25: piešiant ir perkeliant – tas pats alfa_fazes", "F = alfa_fazes(w)" in src and "B = alfa_fazes(w) * w" in src
         and "F = 4 if w <= 24 else 3 if w <= 32 else 2 if w <= 64 else 1" in src and sn.ALFA_MAKS_LAPU == 16)
tikrinti("piešiant – pirma žiūrima senoji karta", "sv = self.seni_kesas.get((tipas, q, kk))" in src)
# 13.25: tikra apkrova – 1440p ekrane 140 % (k = 1, 187 %), 200 besisukančių snaigių: visi posūkiai telpa į vieną kartą
nn = dict(sn.numatytieji()); nn.update(tipai=[40, 30, 12, 25, 10, 18, 12, 8, 14, 12, 7, 4, 8] + [0] * (len(sn.TIPAI) - 13), dydis=187, snaiges_glotnios=True,
    snaiges_sukasi=True, be_apribojimu=True, sniego_senis=False, valytuvai=False, bumbulai=False, egles=False, girliandos=False,
    fejerverkai=False)
a.taikyti_nustatymus(nn)
A2 = sn.AlfaSniegas(); buf2 = []
def naujas2(L):
    b = _ct.create_string_buffer(L * L * 4); buf2.append(b)
    lap = {"dc": 20000 + len(buf2), "bmp": 0, "bits": _ct.addressof(b), "gp": None, "dydis": L, "x": 0, "y": 0, "eil": 0}
    A2.lapai.append(lap); return lap
A2.naujas_lapas = naujas2; A2.naikinti_lapus = lambda lapai: None
A2.nustatyti_dydzius(a.k, 187)
sukimo_k = sn.SUKIMO_KADRAI / (2 * math.pi)
sukurta = []
for i in range(30 * 20):
    laikas[0] += 1 / 30; a._kadras(); t = laikas[0]
    for f in a.snaiges:
        tipas = f[sn.STIPAS]
        if f[sn.STASKAI] is None: continue
        q = max(1, int(f[sn.SR] / A2.zingsniai[tipas] + 0.5))
        k_ = (int(f[sn.SFAZE] * sukimo_k) + int((t * f[sn.SSUKIMAS] / sn.TIPU_PERIODAI[tipas] + f[sn.SSUK_FAZE]) % 1.0
                                                  * sn.SUKIMO_KADRAI)) % sn.SUKIMO_KADRAI
        if (tipas, q, k_) not in A2.kesas:
            c_, w_ = sn.alfa_matmenys(sn.TIPAI[tipas][1], q * A2.zingsniai[tipas], 0)
            lap_, x_, y_ = A2.vieta(sn.alfa_fazes(w_) * w_)
            A2.kesas[(tipas, q, k_)] = (lap_["dc"], x_, y_, w_, c_); sukurta.append(i)
tikrinti("140 % 1440p: piešiniai telpa (be naujų kartų), po 10 s nebekuriami", A2.d_kartos == 0 and len(A2.lapai) <= 12
         and not [i for i in sukurta if i >= 300], (A2.d_kartos, len(A2.lapai), len(sukurta), len([i for i in sukurta if i >= 300])))
A2.lapai = []; buf2.clear()
# 13.25: pakeitus dydį – senieji piešiniai lieka pakaitalais
A3 = sn.AlfaSniegas(); buf3 = []
def naujas3(L):
    b = _ct.create_string_buffer(16); buf3.append(b)
    lap = {"dc": 30000 + len(buf3), "bmp": 0, "bits": _ct.addressof(b), "gp": None, "dydis": L, "x": 0, "y": 0, "eil": 0}
    A3.lapai.append(lap); return lap
A3.naujas_lapas = naujas3; A3.naikinti_lapus = lambda lapai: None
A3.nustatyti_dydzius(1.0, 100)
z0 = list(A3.zingsniai)
for q in (3, 4, 5):
    for k_ in range(3):
        lap_, x_, y_ = A3.vieta(96); A3.kesas[(5, q, k_)] = (lap_["dc"], x_, y_, 24, 13)
seni_l = list(A3.lapai)
A3.nustatyti_dydzius(1.0, 300)
pk = A3.pakaitalai.get((5, 1))
tikrinti("pakeitus dydį – piešiniai tampa pakaitalais (spindulys pagal seną žingsnį), kartų skaičius nekinta",
         not A3.kesas and A3.seni_lapai == seni_l and not A3.seni_kesas and A3.d_kartos == 0 and pk is not None
         and sorted(r for r, v in pk) == [q * z0[5] for q in (3, 4, 5)], (pk, A3.d_kartos))
lap_, x_, y_ = A3.vieta(96); A3.kesas[(5, 9, 0)] = (lap_["dc"], x_, y_, 24, 13)
A3.nustatyti_dydzius(1.0, 500)
tikrinti("vėl pakeitus (nauji dar nespėjo) – lieka ankstesni pakaitalai", A3.pakaitalai.get((5, 1)) == pk and A3.seni_lapai == seni_l
         and not A3.kesas and not A3.lapai)
tikrinti("piešiant: pirma ±posūkis, tada pakaitalas, tada bet kuris; po 60 kadrų be jų – lapai atlaisvinami",
         src.index("pk = self.pakaitalai.get((tipas, kk))") < src.index("v = bet_kuris.get((tipas, q, var))")
         and "self.be_pakaitalu > 60 and not self.seni_kesas" in src)
A3.isvalyti_kesa()
tikrinti("išvalius – pakaitalų nelieka", not A3.pakaitalai and not A3.seni_lapai)
A.isvalyti_kesa()
tikrinti("išvalius – abi kartos tuščios", not A.lapai and not A.seni_lapai and not A.seni_kesas and not A.kesas)


print("11. (13.25) Ribos: negyvosios zonos, sniego minimumai, kadrų dažniai")
R, L = sn.RIBOS, sn.RIBOS_LAISVOS
tikrinti("sniego minimumai: languose 4 / 2, apačioje 5 / 3", R["max_aukstis_languose"][0] == 4 and L["max_aukstis_languose"][0] == 2
         and R["max_aukstis"][0] == 5 and L["max_aukstis"][0] == 3)
tikrinti("bumbuliukai – padėtys 1–8 (13.68), girliandose iki 60 lempučių", R["bumbulu_dydis"] == (1, 8) and R["girliandu_kiekis"] == (4, 60))
tikrinti("išplėstose: sūkuriai iki 20, šou nuo 10 s, kadrai 15–240", L["gusiai"] == (0, 20) and L["fejerverku_trukme"][0] == 10
         and L["fps"] == (15, 240) and R["fps"] == (30, 120))
tikrinti("išplėstos ribos ne siauresnės už įprastas", all(L[r][0] <= R[r][0] and L[r][1] >= R[r][1] for r in R), 
         [r for r in R if not (L[r][0] <= R[r][0] and L[r][1] >= R[r][1])])
import tempfile, os
def ikelti(**kw):
    f = tempfile.NamedTemporaryFile("w", suffix=".json", delete=False, encoding="utf-8"); json.dump(kw, f); f.close()
    try: return a.ikelti_nustatymus(f.name)
    finally: os.unlink(f.name)
tikrinti("byloje kadrai – į artimiausią galimą (įprastose 30–120)", [ikelti(fps=v)["fps"] for v in (10, 20, 50, 100, 144, 500)]
         == [30, 30, 60, 120, 120, 120])
tikrinti("byloje kadrai – išplėstose ir 15, 240", [ikelti(fps=v, be_apribojimu=True)["fps"] for v in (10, 20, 25, 50, 165, 200, 500)]
         == [15, 15, 30, 60, 120, 240, 240])
n_ = dict(sn.numatytieji()); n_.update(fps=240, gusiai=20, max_aukstis=3); sn.apriboti_iprastai(n_)
tikrinti("išjungus išplėstas – kadrai, sūkuriai, aukštis į įprastas", (n_["fps"], n_["gusiai"], n_["max_aukstis"]) == (120, 10, 5))
# negyvosios zonos – 1080p (k = 1, P = 2)
a.k, a.P = 1.0, 2
ribos = {}
tikrinti("13.51: seniai ir valytuvai – padėtys 1–5, 13.65: girliandos, 13.68: bumbuliukai 1–8, be % ribos",
         a.mazinimo_riba("senio_dydis") is None and a.mazinimo_riba("valytuvu_dydis") is None
         and a.mazinimo_riba("girliandu_dydis") is None and a.mazinimo_riba("bumbulu_dydis") is None)
a.n["snaigiu_stilius"] = "pikseliai"; ribos["dydis"] = a.mazinimo_riba("dydis")
tikrinti("1080p riba: snaigės 58", {r: math.ceil(v - 1e-9) for r, v in ribos.items()} == {"dydis": 58}, ribos)
blogi = []
for r, v in ribos.items():  # tikrai: žemiau ribos – tas pats langelis (1 px), virš – didesnis
    m = math.ceil(v - 1e-9)
    if r == "dydis": f_ = lambda d: max(1.0, sn.PIKS_SNAIGES_LANGELIS * a.k * d / 100)
    elif r == "girliandu_dydis": f_ = lambda d: max(1.0, a.P * 1.12 * d / 100)
    elif r == "senio_dydis": f_ = lambda d: sn.senio_pikselis(a.P, d)
    elif r == "valytuvu_dydis": f_ = lambda d: max(1.0, max(1, int(round(a.P * 1.5))) * d / 100)
    else: f_ = lambda d: sn.bumbulo_matmenys(6, a.P, d)[1:]
    if not (f_(m - 1) == f_(m - 2) and f_(m + 1) != f_(m)): blogi.append((r, m, f_(m - 2), f_(m - 1), f_(m), f_(m + 1)))
tikrinti("ribos atitinka piešimą (žemiau nekinta, virš – keičiasi)", not blogi, blogi)
a.n["dydis"] = 58; a.n["bumbulai"] = a.n["snaiges"] = True
tikrinti("⚠ žemiau ribos, ne ties ja", a.ispejimas("dydis") is None and a.ispejimas("bumbulu_dydis") is None
         and "dydis" in a.ISPEJIMU_RAKTAI)
a.n["dydis"] = 50
tikrinti("pixel art snaigės 50 % – ⚠, glotnios – ne", a.ispejimas("dydis") is not None and
         (a.n.__setitem__("snaigiu_stilius", "iprastos") or a.ispejimas("dydis") is None))
a.k, a.P = 2.0, 5
a.n["dydis"] = 50; a.n["snaigiu_stilius"] = "pikseliai"
tikrinti("4K – 50 % jau mažėja (be ⚠)", a.ispejimas("dydis") is None)
a.n["be_apribojimu"] = True; a.kurti_sasaja(); root.update()
def kadru_mygtukai():
    rez = []
    def eiti_(w):
        for c in w.winfo_children():
            if c.winfo_class() == "TRadiobutton" and str(c.cget("variable")) == str(a.kint["fps"]): rez.append(int(c.cget("value")))
            eiti_(c)
    eiti_(root); return rez
k1 = kadru_mygtukai()
a.n["be_apribojimu"] = False; a.kurti_sasaja(); root.update()
tikrinti("kadrų mygtukai: išplėstose 15–240, įprastose 30–120", k1 == [15, 30, 60, 120, 240] and kadru_mygtukai() == [30, 60, 120],
         (k1, kadru_mygtukai()))

# 13.27: išjungtoje skiltyje – be įspėjimo; skilties varnelė atnaujina spalvą
a.k, a.P = 1.0, 2
a.n["dydis"] = 20; a.n["snaiges"] = True; a.n["snaigiu_stilius"] = "pikseliai"
et = a.etiketes.get("dydis")
a.atnaujinti_skiltis(); root.update()
buvo_oranz = et is not None and str(et.cget("foreground")) == sn.ISPEJIMO_SPALVA
a.n["snaiges"] = False; a.atnaujinti_skiltis(); root.update()
tikrinti("13.27: išjungus skiltį – ⚠ nebėra, pavadinimas nebe oranžinis", buvo_oranz and a.ispejimas("dydis") is None
         and str(et.cget("foreground")) != sn.ISPEJIMO_SPALVA, (buvo_oranz, str(et.cget("foreground")) if et else None))
tikrinti("13.27: kiekvienam dydžiui – jo skiltis", all(a.n.get(sk) is not None for sk in a.DYDZIO_SKILTIS.values())
         and set(a.DYDZIO_SKILTIS) <= set(a.ISPEJIMU_RAKTAI))
a.n["snaiges"] = True; a.n["dydis"] = 100
tikrinti("13.27: vėluojantis kadras – pagal tikrąjį periodą", "if nuokr > 0.5 * tikslas:" in src
         and "nuokr > 0.5 * 1000 / self.n[\"fps\"]" not in src)


print("12. (13.28) Septinto audito pataisos")
src = open(sys.argv[1], encoding="utf-8").read()
e1 = {"x": 500.0, "kryptis": 1, "pav": ("zeme",), "sveikinasi": ("s", 0.0), "pamojavo": True}
e2 = {"x": 560.0, "kryptis": -1, "pav": ("zeme",), "sveikinasi": ("s", 0.0), "pamojavo": True}
a.valyt_susidurimas(e1, e2, ([0.0] * 400, 0, 1000, 0, 1200))
tikrinti("susidūrus – sveikinimasis nutraukiamas abiem", not e1["sveikinasi"] and not e2["sveikinasi"] and e1["atgal"] > 0
         and not e1["pamojavo"])
tikrinti("išvengiant – sveikinimasis nutraukiamas, besisveikinantis nevengia",
         'e.update(kryptis=-d, sveikinasi=None, pamojavo=False)' in src and 'and not e.get("sveikinasi") \\' in src)
tikrinti("atkarpa kerta stačiakampį", sn.atkarpa_kerta(0, 0, 100, 0, 40, -5, 50, 5) and not sn.atkarpa_kerta(0, 0, 30, 0, 40, -5, 50, 5)
         and sn.atkarpa_kerta(45, -20, 45, 20, 40, -5, 50, 5) and not sn.atkarpa_kerta(0, 10, 100, 10, 40, -5, 50, 5)
         and sn.atkarpa_kerta(45, 0, 45, 0, 40, -5, 50, 5))
tirpo = []
_zi = a.ziburelis_istirpsta; a.ziburelis_istirpsta = tirpo.append
a.ziburelai.append({"busena": "budi", "x": 300.0, "y": 200.0}); a.P = 2
d_ = {"x": 270.0, "y": 200.0, "vx": 1500.0, "vy": 0.0}  # per 1/15 s – 100 px, kiaurai pro 24 px zoną
a.gniuzte_pataike_kitur(d_, 1 / 15)
a.ziburelai.pop(); a.ziburelis_istirpsta = _zi
tikrinti("greita gniūžtė nebepraskrenda kiaurai žiburėlio", d_.get("i_seni") and len(tirpo) == 1)
s_ = {"mina": 0.0}
tikrinti("senio minos kaupiklis – %= (nebeauga)", 's_["mina"] %= S' in src)
tikrinti("nuo žemės pažerti purslai ant langų nenusileidžia, nuo lango – tik ant ne aukštesnio",
         'not d.get("zeme")' in src and 'st["t"] >= lt - 0.5:' in src and 'd["zeme"] = True' in src)
pg = dict(sn.PARUOSTUKAI)
nust_puga = sn.paruostuko_nustatymai(pg["Pūga"])
nust_ramus = sn.paruostuko_nustatymai(pg["Ramus vakaras"])
tikrinti("paruoštukai: „Pūga“ nebekeičia lempučių animacijos, „Ramus vakaras“ – keičia", "senio_lempuciu_animacija" not in nust_puga
         and nust_ramus.get("senio_lempuciu_animacija") == "sviecia")
a.k, a.P = 1.0, 2; a.n["snaigiu_stilius"] = "pikseliai"
tikrinti("paruoštukai: „Darbui“ 1080p „Pixel art“ – be ⚠, „Pūga“ / „Šventė“ – 90 %", pg["Darbui"]["dydis"] >= a.mazinimo_riba("dydis")
         and pg["Pūga"]["dydis"] == pg["Šventė"]["dydis"] == 90)
a.n["snaigiu_stilius"] = "iprastos"
tikrinti("kalba: „Veikia tik tada, kai“, be „pikseliai“, EN – „Sniegas“, „Stand still“, be tarpo prieš %",
         "Veikia, tik kai" not in src and "pikseliai išnyksta" not in src and "the Snow icon" not in src
         and '"Snow – performance' not in src and "Just stands still" not in src and "below {m} %" not in src
         and "sniego seniai paslysta" in src and "30 – maža apkrova" in src)
tikrinti("išverstas kiekvienas naujas tekstas", all(t_ in sn.EN for t_ in (
    "⚠ Veikia tik tada, kai įjungtos „Snaigės“.", "Sninga lėtai, eglutės, sniego seniai",
    "Ištirpsta – taškai išnyksta po vieną; kitur taip pat po vieną susidaro.")))
# diagnostika
k0 = a.__dict__.get("d_kabliuku_klaidos", 0)
for _ in range(5): a.kabliuko_klaida("bandymas", ValueError("x"))
tikrinti("kabliuko klaidos skaičiuojamos", a.d_kabliuku_klaidos == k0 + 5)
tikrinti("kabliukuose – nebe tylus „pass“", src.count('self.kabliuko_klaida("_lango_ivykis", e_)') == 4
         and 'self.kabliuko_klaida("_perdangos_procedura_", e_)' in src)
irasai = []
_r = sn.ZURNALAS.rasyti; sn.ZURNALAS.rasyti = lambda t_, **kw: irasai.append(t_)
a.__dict__.pop("istekliu_baze", None); a.__dict__.pop("istekliu_pradzia", None)
a.istekliu_sargas((100.0, 500, 300, 0), 1000.0); a.istekliu_sargas((100.0, 500, 300, 0), 1120.0)
a.istekliu_sargas((120.0, 650, 310, 0), 1180.0); n1 = len(irasai)
a.istekliu_sargas((130.0, 900, 310, 0), 1240.0); n2 = len(irasai)
a.istekliu_sargas((130.0, 950, 310, 0), 1300.0); n3 = len(irasai)
tikrinti("GDI nutekėjimo sargas: bazė po ~2 min, pranešama kartą kiekvienam dvigubėjimui", n1 == 0 and n2 == 1 and n3 == 1
         and "GDI auga (+400" in irasai[0], irasai)
irasai.clear()
a.sargai_visada = True
v_ = {"busena": "eina", "x": float("nan"), "y": 100.0, "kryptis": 1}
pr0 = len(a.__dict__.get("sargu_pranesimai", []))
a.seniai.append(v_); a.sargu_zingsnis(1 / 30); a.seniai.remove(v_)
pr = a.__dict__.get("sargu_pranesimai", [])[pr0:]
tikrinti("sargas: nan koordinatė pranešama (ir nenulaužia pranešimo)", any("neskaitinė" in e_[2] and "nan" in e_[2] for e_ in pr), pr)
sn.ZURNALAS.rasyti = _r
P0, k0_ = a.vsync_periodas, a.vsync_kas
a.vsync_periodas, a.vsync_kas = 1 / 120, 1
laikas[0] += 1 / 120; a._kadras(); r120 = a.diag_ribos
a.vsync_periodas, a.vsync_kas = 1 / 60, 4
laikas[0] += 1 / 15; a._kadras(); r15 = a.diag_ribos
a.vsync_periodas, a.vsync_kas = P0, k0_
tikrinti("lėto kadro ir stabtelėjimo ribos – pagal kadro periodą", r120 == (20.0, 16.0) and abs(r15[0] - 80) < 0.1
         and abs(r15[1] - 66.7) < 0.1, (r120, r15))

tikrinti("13.29: čiaudulys apačioje – zeme; sargai: rankos, dreba; LUBOS – ir seniams, blizgesiams",
         'else:  # 13.29: ekrano apačioje' in src and '"rankos", "dreba") else None' in src
         and '("senių", "senio_daleles", MAKS_SENIO_DALELIU)' in src and '("blizgesių", "blizgesiai", BLIZG_MAKS)' in src)

tikrinti("13.30: sveikinimasis – pagal valytuvo laiką e[t]; bumbuliuko kritimas – ne mažiau už pusnies aukštį",
         'not 0 <= e["t"] - sv[1] < 5' in src and 'max(o.get("W", 30), self.n["max_aukstis"] * self.k)' in src)

print("13.31: išplėstos ribos nenukerpamos senų valdiklių juostomis")
import time as _t
a.n["be_apribojimu"] = False; a.be_apribojimu_kint.set(False); a.kurti_sasaja(); root.update()
for (r, v) in (("bumbulu_kiekis", 24), ("senio_kiekis", 10), ("valytuvu_kiekis", 12)):
    nustatyti(**{"bumbulai": True, "sniego_senis": True, "valytuvai": True, "be_apribojimu": True, r: v})
    for _ in range(5): root.update()
    _t.sleep(1.0)
    for _ in range(5): root.update()
    tikrinti(f"A: {r}={v} su išplėstomis ribomis išlieka", a.n[r] == v, (a.n[r], a.n["be_apribojimu"]))
    nustatyti(be_apribojimu=False)
    for _ in range(5): root.update()
    _t.sleep(1.0)
    for _ in range(5): root.update()
    tikrinti(f"A: grįžus į įprastas – {r} ribose", a.leistinos(r)[0] <= a.n[r] <= a.leistinos(r)[1], (a.n[r], a.leistinos(r)))
nustatyti(bumbulai=True, be_apribojimu=False, bumbulu_kiekis=24); root.update(); _t.sleep(1); root.update()
tikrinti("A: įprastos ribos + 24 → apribota iki 12", a.n["bumbulu_kiekis"] == 12, a.n["bumbulu_kiekis"])
nustatyti(bumbulai=True, be_apribojimu=True, bumbulu_kiekis=24); root.update(); _t.sleep(1); root.update()
a.be_apribojimu_kint.set(False); a.perjungti_apribojimus(); root.update(); _t.sleep(1); root.update()
tikrinti("A: išjungus išplėstas varnele – 24 → 12", a.n["bumbulu_kiekis"] == 12, a.n["bumbulu_kiekis"])
sb = a.valdikliai.get("bumbulu_kiekis"); sc = getattr(sb, "slankiklis", None)
blog = []
if sc is not None:
    for p_, lauk in ((1.0, "12"), (0.0, "1")):
        sc.set(p_); root.update(); _t.sleep(1); root.update()
        if a.kint["bumbulu_kiekis"].get() != lauk or a.n["bumbulu_kiekis"] != int(lauk): blog.append((p_, a.kint["bumbulu_kiekis"].get(), a.n["bumbulu_kiekis"]))
tikrinti("A: naudotojo tempiama juosta tebekeičia reikšmę", sc is not None and not blog, blog)
a.kint["bumbulu_kiekis"].set("9"); a.pakeista("bumbulu_kiekis"); root.update(); _t.sleep(0.5); root.update()
tikrinti("A: įvedus skaičių juosta pasislenka", sc is not None and abs(float(sc.get()) - 8 / 11) < 0.02, sc.get() if sc else None)

print("13.31: bumbuliukas monitorių riboje – aukštesnė gretimo ruožo žemė yra siena")
sena_f = sn.gauti_monitorius
sn.gauti_monitorius = lambda: [((0, 0, 2560, 1440), (0, 0, 2560, 1400)), ((-1920, 200, 0, 1280), (-1920, 200, 0, 1240))]
a.tikrinti_ekranus()  # gauti_monitorius grąžinamas tik bandymo gale – kitaip kadrų ekranų patikra juos atstatytų
langai.clear(); random.seed(1331)
nustatyti(bumbulai=True, bumbulu_kiekis=1, bumbulu_dingsta=False, vejas_ijungtas=False, kaupimasis=False)
eiti(3)
i1 = next(i for i, (c1, c2, p) in enumerate(a.zemes_ruozai) if c1 * sn.STULPELIS == 1920)
b = a.bumbulai[0]
def fizika(sek, f=None):  # tik šio bumbuliuko fizika – be atsitiktinių šuoliukų, susidūrimų ir atsiradimų
    _rr = random.random; random.random = lambda: 0.5
    try:
        for i in range(int(sek * 30)):
            laikas[0] += 1 / 30; a.bumbulo_fizika(b, 1 / 30, laikas[0], True)
            if f: f(i)
    finally:
        random.random = _rr
blogi = []
for bandymas in range(3):
    b.update(busena="rieda", ore=False, pav=("zeme", i1), st=None, x=1920 + b["r"] + 2 + bandymas * 5, v=-80.0 - 60 * bandymas,
             vy=0.0, stumt=9.0)
    b["y"] = a.bumbulo_pavirsius(b, b["x"])[0]; a.bumbulo_ribos(b); y_ = b["y"]
    fizika(2, lambda i: blogi.append(("rieda", bandymas, round(b["x"]), round(b["y"]), b["pav"])) if b["y"] < y_ - 6 else None)
tikrinti("B: riedantis į aukštesnės žemės kraštą atsimuša, ant jos neužšoka", not blogi and b["pav"] == ("zeme", i1), (blogi[:3], b["pav"]))
blogi = []
for v_ in (-150.0, -400.0):
    b.update(busena="rieda", ore=True, pav=None, st=None, x=1935.0, y=1385.0, v=v_, vy=60.0, w=0.0)
    fizika(3, lambda i: blogi.append(("ore", v_, round(b["x"]), round(b["y"]), b["pav"])) if b["pav"] == ("zeme", i1 - 1) else None)
    if b["pav"] != ("zeme", i1): blogi.append(("galas", v_, b["pav"], round(b["x"]), round(b["y"])))
tikrinti("B: krentantis prie aukštesnės žemės sienos nusileidžia ant savo žemės", not blogi, blogi[:3])
# priešinga kryptis: nuo aukštesnės žemės nurieda žemyn – kaip anksčiau
b.update(busena="rieda", ore=False, pav=("zeme", i1 - 1), st=None, x=1920 - b["r"] - 3, v=120.0, vy=0.0, stumt=9.0)
b["y"] = a.bumbulo_pavirsius(b, b["x"])[0]; a.bumbulo_ribos(b)
fizika(3)
tikrinti("B: nuo aukštesnės žemės nurieda ir nukrenta ant žemesnės", b["pav"] == ("zeme", i1) and abs(b["y"] - 1400) < 20, (b["pav"], b["y"]))
sn.gauti_monitorius = sena_f; a.tikrinti_ekranus()

a.slinkties_stilius()
_st = sn.ttk.Style(root)
tikrinti("13.32/13.35: slinkties rankenėlė ir takelis – savi paveikslėliai (vienodi Tk 8.6 ir Tk 9)",
         len(a.__dict__.get("slinkties_rankeneles", ())) == 3 and "Maza.Horizontal.Scale.slider" in _st.element_names()
         and str(_st.layout(sn.SLINKTIES_STILIUS)).count(".Maza.Horizontal.Scale.trough") == 1
         and all(e_ in _st.element_names() for e_ in a.slinkties_takeliai.values()), (_st.layout(sn.SLINKTIES_STILIUS), a.__dict__.get("slinkties_takeliai")))

print("13.34: slinkties juostą pagauti lengviau")
langai.clear()
nustatyti(bumbulai=True, bumbulu_kiekis=4)
a.kurti_sasaja()
for _ in range(10): root.update()
sb = a.valdikliai["bumbulu_kiekis"]; sc = sb.slankiklis
def ev(seq, x, y=None):
    sc.event_generate(seq, x=x, y=sc.winfo_height() // 2 if y is None else y); root.update()
def kiek():
    return int(float(a.kint["bumbulu_kiekis"].get()))
def palaukti():
    root.update(); _t.sleep(0.9); root.update()
root.deiconify(); root.update(); w = sc.winfo_width(); h = sc.winfo_height(); 
x0, x1 = sc.coords(0.0)[0], sc.coords(1.0)[0]
ev("<Button-1>", x1 - 2); ev("<B1-Motion>", x1); ev("<ButtonRelease-1>", x1); palaukti()
tikrinti("C: spustelėjus takelio gale – iškart 12", kiek() == 12, kiek())
ev("<Button-1>", (x0 + x1) // 2); ev("<B1-Motion>", x0 + 2); ev("<B1-Motion>", x0 - 10); ev("<ButtonRelease-1>", x0 - 10); palaukti()
tikrinti("C: spustelėjus viduryje ir tempiant į kairę – 1", kiek() == 1, kiek())
xt = int(x0 + (x1 - x0) / 3)
ev("<Button-1>", xt); ev("<ButtonRelease-1>", xt); palaukti()
tikrinti("C: spustelėjus trečdalyje (be tempimo) – reikšmė ties trečdaliu, ne kraštas", 4 <= kiek() <= 5, kiek())
ev("<Button-1>", x0 - 3); ev("<ButtonRelease-1>", x0 - 3); palaukti()
xr = sc.coords(float(sc.get()))[0]
ev("<Button-1>", int(xr) + 3, 1); ev("<ButtonRelease-1>", int(xr) + 3, 1); palaukti()
tikrinti("C: pagavus pačią rankenėlę (net viršutiniame krašte) – nešokteli", kiek() == 1, kiek())
ev("<Button-1>", int(xr) + 3, h - 1); ev("<B1-Motion>", int(xr) + 3 + int((x1 - x0) / 2), h - 1); ev("<ButtonRelease-1>", 0); palaukti()
tikrinti("C: tempiant rankenėlę puse juostos – vidurio reikšmė", 5 <= kiek() <= 8, kiek())
ev("<Enter>", 5)
tikrinti("C: užvedus – rodyklė ranka", str(sc.cget("cursor")) == "hand2")
sc.state(["disabled"]); sb.state(["disabled"]); v0 = kiek()
ev("<Enter>", 5); ev("<Button-1>", x1); ev("<ButtonRelease-1>", x1); palaukti()
tikrinti("C: papilkėjusi – nekeičia, rodyklė įprasta", kiek() == v0 and str(sc.cget("cursor")) == "", (kiek(), sc.cget("cursor")))
sc.state(["!disabled"]); sb.state(["!disabled"])
tikrinti("C: juostos aukštis ≤ laukelio, eilutė nepaaukštėjo", h <= sb.winfo_height() + 1, (h, sb.winfo_height()))
v0 = kiek()
_fg0 = root.focus_get  # 13.53 (iš „Gemini“ testų): fokusas – pakaitalu, ne focus_force
root.focus_get = lambda: sc
try:
    sc.event_generate("<<NextChar>>"); palaukti()
    sc.event_generate("<<PrevLine>>"); palaukti(); v_aukst = kiek()
    sc.event_generate("<<NextLine>>"); palaukti()
    tikrinti("13.35: ↑ didina, ↓ mažina – kaip skaičiaus laukelyje", v_aukst == v0 + 2 and kiek() == v0 + 1, (v0, v_aukst, kiek()))
    v1 = kiek(); sc.event_generate("<<PrevWord>>"); palaukti()
    tikrinti("C: rodyklės – po vieną (→ +1), Ctrl+← – 10 atgal iki ribos", v1 == v0 + 1 and kiek() == 1, (v0, v1, kiek()))
finally:
    root.focus_get = _fg0

print(f"{sum(REZ)}/{len(REZ)}")
root.destroy()
