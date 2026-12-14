"""13.85: nustatymų lango peržiūros – ar jos atrodo ir juda taip, kaip tikėtųsi žmogus (ne tik ar logika teisinga).
Kiekvienas patikrinimas pagautų bent vieną 2026-12-12 naudotojo rastą klaidą:
  A. kadrų dažnis: kiekviena judanti peržiūra perpiešiama ≥ 25 k./s (vėjas ir fejerverkai buvo 20, žiburėliai 11);
  B. senis eidamas juda vienodais žingsniais (buvo 1, 1, 0 taško – „kadruoja“); valytuvas – irgi;
  C. į kairę žiūrintis senis – tikslus veidrodinis į dešinę žiūrinčio atvaizdas (apsisukus akis padidėdavo);
  D. visų peržiūrų užrašai – vieno šrifto ir spalvos, vienodai nuo krašto; kintantis užrašas nešokinėja;
  E. bumbuliukų raštų / spalvų ženkliukų langelis – ne smulkesnis už peržiūrų (1 px atrodė „per ryškiai“)."""
from tkinter import messagebox
for _nm in ("showinfo", "showerror", "showwarning"): setattr(messagebox, _nm, lambda *a_, **k: None)
messagebox.askyesno = lambda *a_, **k: True
REZ = []
def tikrinti(pav, sal, info=""):
    REZ.append(bool(sal)); print(("  OK  " if sal else "  KLAIDA ") + pav + (f"  [{info}]" if info else ""), flush=True)
random.seed(1)
nn = dict(sn.numatytieji())
nn.update(sniego_senis=True, senio_stovi=False, valytuvai=True, bumbulai=True, egles=True, ziburelu_kiekis=2,
          fejerverkai=True, vejas_ijungtas=True)
a.taikyti_nustatymus(nn)
a.rodyti_nustatymus()
for _ in range(20): root.update(); time.sleep(0.02)
DT = getattr(sn, "VALYT_PERZ_MS", 33) / 1000

# ---------- A. kadrų dažnis (tikru laiku, kaip pas naudotoją: pelė virš peržiūros)
DROBES = {"senis": "senio_drobe", "valytuvai": "valyt_drobe", "bumbulai": "bumbulu_drobe", "vejas": "vejo_drobe",
          "fejerverkai": "fj_drobe", "egles (žiburėliai)": "egliu_drobe"}
pagal_w = {}
for vardas, attr in DROBES.items():
    c = getattr(a, attr, None)
    if c is not None:
        pagal_w[str(c)] = vardas
kiek = dict.fromkeys(DROBES, 0)
_del = tk.Canvas.delete
paskutinis = {}
def skaiciuoti(self, *args):  # vienas perpiešimas gali trinti kelis kartus – skaičiuojami tik > 5 ms vienas nuo kito
    v = pagal_w.get(str(self))
    if v:
        t_ = time.perf_counter()
        if t_ - paskutinis.get(v, 0) > 0.005: kiek[v] += 1
        paskutinis[v] = t_
    return _del(self, *args)
tk.Canvas.delete = skaiciuoti
a.uzvesta.update({"senis", "valytuvai", "bumbulai", "egles", "fejerverkai"})
a.vejo_fokusas = True
t0 = time.perf_counter()
while time.perf_counter() - t0 < 3.0:
    root.update(); time.sleep(0.002)
trukme = time.perf_counter() - t0
tk.Canvas.delete = _del
a.uzvesta.clear(); a.vejo_fokusas = False
for v, n in kiek.items():
    tikrinti(f"A. peržiūra „{v}“ perpiešiama ≥ 25 k./s", n / trukme >= 25, f"{n / trukme:.0f} k./s")
for _ in range(10): root.update()

# ---------- B. žingsnių tolygumas
def senio_kunas_x():
    c = a.senio_drobe
    xs = [c.coords(i)[0] for i in c.find_all() if c.type(i) == "rectangle" and c.coords(i)[1] < sn.PERZ_SENIO_ZEME - 1]
    return min(xs) if xs else None
for lyg in range(1, 6):
    a.n["senio_dydis"] = lyg
    p = a.senio_perziura
    p.update(busena="eina", kryptis=1, x=float(sn.pp("seniai") * 0.3), t=0.0, iki_pauzes=999, faze=0.0, daleles=[])
    zingsniai, x_ = [], None
    for i in range(40):
        a.animuoti_senio_perziura(DT)
        x = round(p["x"], 3)
        if x_ is not None and p["busena"] == "eina" and p["kryptis"] == 1: zingsniai.append(round(x - x_, 3))
        x_ = x
    tikrinti(f"B. senis (dydis {lyg}) eina vienodais žingsniais", len(set(zingsniai)) == 1 and zingsniai[0] > 0,
             sorted(set(zingsniai)))
for lyg in (1, 3, 5):
    a.n["valytuvu_dydis"] = lyg
    p = a.valyt_perziura
    zingsniai, x_ = [], None
    for i in range(60):
        k_ = p.get("kryptis")
        a.animuoti_valyt_perziura(DT)
        x = p["x"]
        if x_ is not None and p.get("kryptis") == k_ and x != x_: zingsniai.append(round(abs(x - x_), 3))
        x_ = x
    # piešiama sveikais taškais – kiek kartų iš eilės vaizdas nepajudėjo, nors valytuvas važiuoja
    piesta = [int(v) for v in zingsniai]
    tikrinti(f"B. valytuvas (dydis {lyg}) važiuoja be sustojimų", bool(zingsniai) and len(set(zingsniai)) <= 2
             and min(zingsniai) >= 0.99, sorted(set(zingsniai))[:6])

# ---------- C. senis apsisukęs – veidrodinis atvaizdas (14.14: forma; šviesa iš kairės – tonai sulyginami)
TONAI = {sn.SENIO_SPALVOS[k]: "sniegas" for k in "WVw"}
TONAI.update({sn.SENIO_SPALVOS[k]: "gele" for k in "Pp" if k in sn.SENIO_SPALVOS})
TONAI.update({sn.SENIO_SPALVOS[k]: "saka" for k in "Bb"}); TONAI.update({sn.SENIO_SPALVOS[k]: "uoga" for k in "Mm"})  # 14.15
for _s in sn.SENIO_SALIKAI:
    for _c in (_s[0], _s[1], sn._maisyti(_s[0], "#ffffff", 0.4)):
        TONAI[_c] = "salikas" + _s[0]
def taskai(c):
    px = {}
    for i in c.find_all():
        if c.type(i) != "rectangle": continue
        x1, y1, x2, y2 = [round(v) for v in c.coords(i)]
        if y1 >= sn.PERZ_SENIO_ZEME - 1 and y2 >= sn.PERZ_SENIO_H - 1: continue  # žemė
        f = c.itemcget(i, "fill")
        f = TONAI.get(f, TONAI.get(f.lower(), f))
        for yy in range(y1, y2):
            for xx in range(x1, x2): px[(xx, yy)] = f
    return px
blogi = []
for lyg in range(1, 6):
    a.n["senio_dydis"] = lyg
    p = a.senio_perziura
    vaizdai = {}
    for kr in (1, -1):
        p.update(busena="stovi", kryptis=kr, x=float(sn.pp("seniai") // 2), t=0.0, stoveti=999, daleles=[], sniegas=0.0)
        p.pop("tempiamas", None)
        a.piesti_senio_perziura()
        vaizdai[kr] = taskai(a.senio_drobe)
    d, k = vaizdai[1], vaizdai[-1]
    if d and k:
        xd = min(x for x, _ in d) + max(x for x, _ in d); xk = min(x for x, _ in k) + max(x for x, _ in k)
        # atspindys savo ribose (a + b − x), tada pastumiamas į kairiojo ribas; nelyginis skirtumas – pločiai skiriasi
        poslinkis = (xk - xd) // 2
        veidr = {(xd - x + poslinkis, y): f for (x, y), f in d.items()}
        skirt = len(set(veidr.items()) ^ set(k.items())) if (xk - xd) % 2 == 0 else -1
        if skirt: blogi.append((lyg, skirt))
tikrinti("C. į kairę žiūrintis senis – tikslus veidrodinis atvaizdas (visi 5 dydžiai)", not blogi,
         f"dydis, skirtingų taškų: {blogi}")

# ---------- D. užrašai
uzr = []
def rinkti():
    for v, attr in DROBES.items():
        c = getattr(a, attr, None)
        if c is None: continue
        W, H = int(c.cget("width")), int(c.cget("height"))
        for i in c.find_all():
            if c.type(i) == "text" and c.itemcget(i, "text").strip():
                b = c.bbox(i)
                uzr.append((v, c.itemcget(i, "font"), c.itemcget(i, "fill"), c.itemcget(i, "text"), b, W, H))
a.vejo_fokusas = True
for i in range(900):  # visas vėjo ciklas (ramu → gūsis → rimsta)
    a.vejo_perziuros_zingsnis(DT); a.piesti_vejo_perziura(judama=True)
    if i % 30 == 0: rinkti()
a.vejo_fokusas = False; a.piesti_vejo_perziura()
for i in range(30): a.fejerverku_perziuros_zingsnis()
a.piesti_fejerverku_perziura(); a.piesti_senio_perziura(); a.piesti_egliu_perziura()
rinkti()
sriftai = {(f, sp) for _, f, sp, *_ in uzr}
tikrinti("D. visų peržiūrų užrašai – vieno šrifto ir spalvos", len(sriftai) == 1, sorted(sriftai))
nuo_krasto = set()
for v, f, sp, t, b, W, H in uzr:
    nuo_krasto.add(min(b[1], H - b[3]))
tikrinti("D. užrašai vienodai nuo viršaus / apačios", len(nuo_krasto) == 1, sorted(nuo_krasto))
vejo = [(b[0], t) for v, f, sp, t, b, W, H in uzr if v == "vejas" and "·" in t]
kaires = {x for x, _ in vejo}
tikrinti("D. kintantis vėjo užrašas nešokinėja (pradžia vietoje)", len(vejo) > 3 and len(kaires) == 1,
         f"{len(kaires)} skirtingos pradžios, pvz. {sorted({t.split('·')[-1].strip() for _, t in vejo})}")

# ---------- E. ženkliukų langelis
L = {getattr(j, "L", 2) for g in ("bumbulu_rastai", "bumbulu_spalvos") for j in a.valdikliu_grupes.get(g, ())}
tikrinti("E. bumbuliukų ženkliukų langelis ≥ 2 px (kaip peržiūrose)", L and min(L) >= 2, sorted(L))
print(f"{sum(REZ)}/{len(REZ)}")
a.baigti()
