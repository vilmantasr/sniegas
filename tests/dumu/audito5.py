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
tikrinti("sukimasis ∝ √dt", "rnd.uniform(-7, 7) * math.sqrt(dt / 30)" in src)
rms = {}
for dt_ in (1 / 30, 1 / 120):
    kampai = []
    for _ in range(400):
        k_ = 0.0
        for _ in range(int(1.5 / dt_)): k_ += random.uniform(-7, 7) * math.sqrt(dt_ / 30)
        kampai.append(k_)
    rms[dt_] = math.sqrt(sum(x * x for x in kampai) / len(kampai))
tikrinti("30 ir 120 kadrų/s – panašus vingiavimas (±15 %)", abs(rms[1 / 30] / rms[1 / 120] - 1) < 0.15, rms)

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
for kr in (1, -1):
    kel, c0 = siena(kr)
    for _ in range(6): a.kelio_slinkimas(1 / 30)
    paveikta = [c for c in range(len(kel)) if abs(kel[c] - (30.0 + a.kelio_ribos()[c] if (c >= c0) == (kr > 0) and c0 - 20 <= c < c0 + 20 else 0.0)) > 0.5]
    skirt.append(len(paveikta))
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
tikrinti("ramiai – nutūpusioms", 'ziburelio_taskai("zvaigzde", v["t"], ramiai=v["busena"] == "budi")' in src)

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
random.seed(7); nustatyti(sniego_senis=True, senio_kiekis=2, senio_dydis=50, senio_stovi=True); eiti(4)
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
tikrinti("plasnojimas – pasvirę lėtėja (kaip komentare)", "max(0.15, 1 + f[SPLASNOJIMAS] * plasn * (0.358 - 2.0 * sfz * sfz))" in src)
tikrinti("AlfaSniegas: q ≥ 1", "q = max(1, int(f[SR] / zingsniai[tipas] + 0.5))" in src)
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
lap, x, y = A.vieta(4 * 30)
for eil in range(120):
    _ct.memmove(lap["bits"] + ((y + eil) * 1024 + x) * 4, bytes((eil * 7 + j) % 256 for j in range(480)), 480)
raktas = (11, 5, 3); A.kesas[raktas] = (lap["dc"], x, y, 30, 17)
while not A.seni_lapai: A.vieta(136)
tikrinti("prisipildžius – senoji karta, naujoji tuščia", raktas in A.seni_kesas and raktas not in A.kesas and len(A.lapai) <= 1)
nv = A.perkelti(raktas, A.seni_kesas[raktas])
nl = next(l_ for l_ in A.lapai if l_["dc"] == nv[0])
gerai = all(_ct.string_at(nl["bits"] + ((nv[2] + eil) * 1024 + nv[1]) * 4, 480) == bytes((eil * 7 + j) % 256 for j in range(480))
            for eil in range(120))
tikrinti("perkeltas piešinys – toks pat, naujoje kartoje", gerai and A.kesas.get(raktas) == nv and nv[3:] == (30, 17))
senas_v = A.seni_kesas[raktas]
while A.vieta(120, gali_valyti=False) is not None: pass  # tokio pat dydžio – kad neliktų vietos ir jo eilėje
kartos = A.d_kartos
tikrinti("naujoji karta pilna – perkelti grąžina senąjį (nevalo)", A.perkelti(raktas, senas_v) == senas_v
         and len(A.lapai) == sn.ALFA_MAKS_LAPU and A.d_kartos == kartos and A.seni_kesas.get(raktas) == senas_v)
tikrinti("piešiant – pirma žiūrima senoji karta", "sv = self.seni_kesas.get((tipas, q, k_))" in src)
A.isvalyti_kesa()
tikrinti("išvalius – abi kartos tuščios", not A.lapai and not A.seni_lapai and not A.seni_kesas and not A.kesas)

print(f"{sum(REZ)}/{len(REZ)}")
root.destroy()
