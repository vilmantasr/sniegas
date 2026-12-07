# Dalinio statinio perpiešimo tikslumas: statinis sluoksnis piešiamas į PIL drobę (dalinai, kaip programoje),
# pabaigoje palyginama su viso sluoksnio perpiešimu nuo nulio.
from PIL import Image, ImageDraw
laikas = [time.perf_counter()]
sn.time.perf_counter = lambda: laikas[0]
a.kadras = lambda: None
random.seed(int(os.environ.get("SEKLA", "5")))
langai = {1: [200, 75, 1734, 1077, False]}
def enum(cb, lp):
    for h_, v in list(langai.items()):
        a.langu_sarasas.append((h_, tuple(v[:4]), v[4]))
    return 1
SPEC["EnumWindows"] = enum
nn = dict(sn.numatytieji()); nn.update(sniego_senis=False, valytuvai=True, bumbulai=False, fejerverkai=False, egles=False, girliandos=False)
a.taikyti_nustatymus(nn); a.langai_judejo = True
a.vejo_zingsnis = lambda dt: setattr(a, "vejas", 6.0)
def sp(c): return hash(c) & 0x7fffffff
bus = {"d": None}
class Rec(sn.GdiPiesejas):
    def poligonas(self, pts, uzp):
        pts = [int(v) for v in pts]
        if len(pts) >= 6: bus["d"].polygon(list(zip(pts[0::2], pts[1::2])), fill=sp(uzp))
    def staciakampis(self, x1, y1, x2, y2, s_):
        if x2 > x1 and y2 > y1: bus["d"].rectangle([int(x1), int(y1), int(x2) - 1, int(y2) - 1], fill=sp(s_))
    def linija(self, pts, s_):
        pts = [int(v) for v in pts]
        if len(pts) >= 4: bus["d"].line(list(zip(pts[0::2], pts[1::2])), fill=sp(s_))
a.statinis = Rec(a.g, a.sdc)
W, H = a.vw, a.vh
platus = [0]
drobe = [Image.new("I", (W, H), 0)]
o_ps = type(a).perpiesti_statini
def ps(sritis, _cel=None):
    l, t, r, b = (0, 0, W, H) if sritis is None else (a.ribos(*sritis) or (0, 0, 0, 0))
    if r <= l or b <= t: return o_ps(a, sritis)
    if r - l > 1000: platus[0] += 1
    sl = drobe[0].copy(); bus["d"] = ImageDraw.Draw(sl)
    bus["d"].rectangle([l, t, r - 1, b - 1], fill=0)
    rez = o_ps(a, sritis)
    drobe[0].paste(sl.crop((l, t, r, b)), (l, t))
    return rez
a.perpiesti_statini = ps
valyt = 0
ledas = [0]
for i in range(30 * int(os.environ.get("SEK", "90"))):
    laikas[0] += 1/30; a._kadras()
    valyt = max(valyt, len(a.valytuvai))
    if os.environ.get("KIRPTI") and i == 30 * 60:
        a.taikyti_nustatymus(dict(a.n, max_aukstis_languose=5))
    if os.environ.get("KIRPTI") and i == 30 * 62:
        a.taikyti_nustatymus(dict(a.n, max_aukstis_languose=18))
    if any(st.get("ledas") for st in a.langai.values()): ledas[0] += 1
    if i % 30 == 0: root.update()
# likučiai – iki galo
for _ in range(20):
    a.statinio_skaitliklis = 5; a.surinkti_statinius(True)
dal = drobe[0]
drobe[0] = Image.new("I", (W, H), 0); ps(None)
from PIL import ImageChops
dd = ImageChops.difference(dal.convert("RGB") if False else dal, drobe[0]) if False else None
xa, ya = list(dal.getdata()), list(drobe[0].getdata())
idx = [i for i in range(len(xa)) if xa[i] != ya[i]]
print("valytuvų buvo:", valyt, "langų sniegas:", [round(max(st["h"]), 1) for st in a.langai.values()], "žemės maks", round(max(a.aukstis), 1))
print("kadrų su ledu:", ledas[0], "plačių (>1000 px) perpiešimų:", platus[0])
print("skirtingų taškų:", len(idx))
if idx:
    xs = [i % W for i in idx]; ys = [i // W for i in idx]; print("  sritis", min(xs), min(ys), max(xs), max(ys))
