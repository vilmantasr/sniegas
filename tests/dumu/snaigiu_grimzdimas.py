# 15.20: nutūpusi snaigė nugrimzta į sniegą – nepiešiama žemiau paviršiaus ir nedingsta visa iš karto
import math
laikas = [time.perf_counter()]
sn.time.perf_counter = lambda: laikas[0]
a.kadras = lambda: None
random.seed(5)
langai = [(1, (200, 300, 1734, 800), False)]
SPEC["EnumWindows"] = lambda cb, lp: a.langu_sarasas.extend(langai) or 1
S = sn.STULPELIS
piesta = {}  # snaigių kopijavimai šį kadrą: vieta ekrane → vieta atlase
_tb = sn.msimg32.TransparentBlt


def tb(*x):
    piesta.setdefault((int(x[1]), int(x[2])), []).append((x[6] - x[1], x[7]))  # 15.29: šaltinis – nuo vaizdo krašto (juostos)
    return _tb(*x)


sn.msimg32.TransparentBlt = tb
glotnus = []  # 15.34: glotnių snaigių AlphaBlend stačiakampiai šį kadrą (x, y, dešinė, apačia)
_ab = SPEC["AlphaBlend"]


def ab(d, x, y, w, h, *kiti):
    if d == a.alfa.dc:
        glotnus.append((x, y, x + w, y + h))
    return _ab(d, x, y, w, h, *kiti)


SPEC["AlphaBlend"] = ab


def pavirsiai(x, d):
    """Sniego paviršiai (y) stulpelyje x: žemės ir lango."""
    c = int(x // S)
    if 0 <= c < len(a.aukstis) and a.pagrindas[c] is not None:
        yield a.pagrindas[c] - max(a.aukstis[c], a.kelias[c])
        yield a.pagrindas[c] - a.aukstis[c]
    for st in a.langai.values():
        c = int((x - st["l"]) // S)
        if 0 <= c < len(st["h"]) and st["l"] <= x - d and x + d < st["l"] + len(st["h"]) * S:  # 15.31: per kraštą – pro šalį
            yield st["t"] - st["h"][c]


for pav, keisti in (("įprastos", {}), ("glotnios", {"snaiges_glotnios": True})):
    nn = dict(sn.numatytieji())
    nn.update(sniego_senis=False, egles=False, zaisliukai=False, valytuvai=False, girliandos=False, fps=30, vejas=1)
    nn.update(keisti, snaiges_sukasi=True)
    nn["tipai"] = [2 * x for x in nn["tipai"]]
    a.taikyti_nustatymus(nn)
    a.langai_judejo = True
    glotnios = pav == "glotnios"
    nutupe = staiga = zemiau = pasisuko = palyginta = glotniu = 0
    posukis = {}
    for i in range(30 * 12):
        pries = [(f, f[sn.SX], f[sn.SY], f[sn.SDYDIS], max(f[sn.SRIBOS][1]) if f[sn.SRIBOS] else None, f[sn.SGRIMZTA]) for f in a.snaiges]
        laikas[0] += 1 / 30
        piesta.clear()
        glotnus.clear()
        a._kadras()
        if i % 30 == 0:
            root.update()
        # 15.21: nutūpusi sustingsta – piešiama vis tuo pačiu posūkiu (glotnių y poslinkis tarp taškų kinta – netikrinama)
        for f in () if glotnios else a.snaiges:
            if not f[sn.SGRIMZTA]:
                posukis.pop(id(f), None)
            elif f[sn.SSENA] and len(piesta.get(f[sn.SSENA][:2], ())) == 1:
                dabar = piesta[f[sn.SSENA][:2]][0]
                if id(f) in posukis:
                    palyginta += 1
                    pasisuko += posukis[id(f)] != dabar
                posukis[id(f)] = dabar
        for f, x, y, d, riba, grimzta in pries:
            if f[sn.SY] < y - 40 and 0 <= x < a.vw and 0 <= y < a.min_pagrindas + 40:  # nutūpusi grįžo į viršų
                nutupe += 1
                staiga += not grimzta or riba - (y - d) > 5  # dar buvo matoma daugiau kaip 5 taškai
            elif glotnios:
                # jos juostos: viršus – ties floor(y) − c (alfa_matmenys)
                q = a.alfa.zingsniai[f[sn.STIPAS]]
                c, w = sn.alfa_matmenys(sn.TIPAI[f[sn.STIPAS]][1], max(1, int(f[sn.SR] / q + 0.5)) * q,
                                        0 if f[sn.STASKAI] is not None else f[sn.SSKERSMUO])
                kx, ky = math.floor(f[sn.SX]) - c, math.floor(f[sn.SY]) - c
                savos = [g for g in glotnus if g[1] == ky and kx <= g[0] and g[2] <= kx + w]
                if savos and f[sn.SRIBOS]:
                    glotniu += 1
                    x0, pav_ = f[sn.SRIBOS]
                    zemiau += any(g[3] > int(pav_[max(0, min(len(pav_) - 1, (px - x0) // S))] + 0.5)
                                  for g in savos for px in range(g[0], g[2]))
                elif savos:
                    po = [p for p in pavirsiai(f[sn.SX], max(f[sn.SDYDIS], f[sn.SSKERSMUO] // 2) + 2) if p >= f[sn.SY] - 1]
                    zemiau += bool(po) and max(g[3] for g in savos) - 3 > min(po) + 6
            elif f[sn.SGRIMZTA] and f[sn.SSENA]:
                zemiau += f[sn.SSENA][3] > max(f[sn.SRIBOS][1]) + 1
            elif f[sn.SSENA] and not f[sn.SGRIMZTA]:
                # (pavieniai kadrai galimi – snaigė iš šono įskrenda virš lango krašto)
                # dar krinta: žemiausias piešiamas taškas – ne giliau nei artimiausias paviršius po centru
                po = [p for p in pavirsiai(f[sn.SX], max(f[sn.SDYDIS], f[sn.SSKERSMUO] // 2) + 2) if p >= f[sn.SY] - 1]
                zemiau += bool(po) and f[sn.SSENA][3] > max(min(po), max(f[sn.SRIBOS][1]) if f[sn.SRIBOS] else 0) + 6
    print("  OK " if nutupe > 20 and not staiga and zemiau <= nutupe // 50 and (glotniu > 300 or not glotnios) else "  KLAIDA",
          f"snaigės ({pav}) nugrimzta į sniegą [nutūpė {nutupe}, dingo staiga {staiga}, piešta žemiau paviršiaus {zemiau}{f', patikrinta glotnių {glotniu}' if glotnios else ''}]")
    if not glotnios:
        print("  OK " if palyginta > 100 and not pasisuko else "  KLAIDA",
              f"snaigės ({pav}) grimzdamos nesisuka [pasisuko {pasisuko} iš {palyginta}]")
# 15.31: per lango kraštą kyšanti snaigė ant jo nenutupia (likdavo nukirsta ore), telpanti – nutupia
a.taikyti_nustatymus(dict(nn, snaiges_glotnios=False, vejas_ijungtas=False, svyravimas=0))
lapas = next(iter(a.langai.values()))
kr, ds = lapas["l"], lapas["l"] + len(lapas["h"]) * S
blogi = []
for x, tupia in ((kr + 2, False), (ds - 2, False), (kr + 60, True), (ds - 60, True)):
    f = next(f for f in a.snaiges if f[sn.SDYDIS] >= 6)
    f[sn.SX], f[sn.SY], f[sn.SVX], f[sn.SAMP] = x, lapas["t"] - max(lapas["h"]) - 3, 0.0, 0.0
    f[sn.SRIBA], f[sn.SGRIMZTA], f[sn.SRIBOS] = None, 0.0, None
    nutupo, vieta = False, 0
    for _ in range(60):
        laikas[0] += 1 / 30
        a._kadras()
        if f[sn.SGRIMZTA] and not nutupo:
            vieta = f[sn.SX]
        nutupo = nutupo or bool(f[sn.SGRIMZTA] and f[sn.SANT][0])  # (ant lango, ne žemės)
    # (sūkuriai per tą laiką gali užnešti ir į vidų – tada nutūpti turi)
    if nutupo != tupia and not kr <= vieta - f[sn.SDYDIS] <= vieta + f[sn.SDYDIS] <= ds:
        blogi.append((x, nutupo, round(vieta), f[sn.SDYDIS]))
print("  OK " if not blogi else "  KLAIDA", f"snaigės (lango krašte) nutupia tik tilpusios {blogi}")
# 15.29: ant kalvoto sniego snaigė apkerpama pagal paviršių po kiekvienu jos stulpeliu, ne viena tiesia linija
nn["egles"], nn["snaiges_glotnios"], nn["max_aukstis"] = True, False, 80
a.taikyti_nustatymus(nn)
nuozulnus = blogi = pries = 0
for i in range(30 * 25):
    if i % 60 == 0:
        for c in range(len(a.aukstis)):  # kalvos ir pusnis, aukštesnė už kelią (už eglių)
            a.kelias[c] = 6 + 5 * math.sin(c / 5)
            a.aukstis[c] = 26 + 9 * math.sin(c / 6)
    laikas[0] += 1 / 30
    buvo = list(a.aukstis)
    krito = {id(f) for f in a.snaiges if not f[sn.SGRIMZTA]}
    a._kadras()
    for f in a.snaiges:
        if not f[sn.SGRIMZTA] or id(f) not in krito:
            continue
        x0, pav = f[sn.SRIBOS]
        nuozulnus += max(pav) - min(pav) > 3
        for dx, w, h in sn.snaiges_juostos(f[sn.SRIBOS], x0, 0, len(pav) * S, 9999):
            blogi += any(int(pav[(dx + q) // S] + 0.5) != h for q in range(w))
        c = int(f[sn.SX] // S)
        if f[sn.SGYLIS] >= sn.GILUMO_RIBA and f[sn.SY] < a.min_pagrindas - 15 and any(
                all(sn.egle_dengia(e, f[sn.SX] + q, y) for y in (f[sn.SRIBA], f[sn.SRIBA] + 4, a.pagrindas[c] - buvo[c]))
                for e in a.egles for q in (-f[sn.SDYDIS], 0, f[sn.SDYDIS])):
            pries += 1  # (tikrinama ir pagal ankstesnį paviršių: nutūpusi snaigė jį pakelia)
print("  OK " if nuozulnus > 20 and not blogi else "  KLAIDA",
      f"snaigės (ant šlaito) apkerpamos pagal sniego paviršių [ant šlaito {nuozulnus}, ne pagal paviršių {blogi}]")
print("  OK " if not pries else "  KLAIDA", f"snaigės (priešais eglę) nenutupia ant pusnies už jos [nutūpė {pries}]")
# 15.32: krintanti snaigė apkerpama pagal naują vietą, o ne pagal tą, kurioje buvo praėjusį kadrą (stiprus vėjas)
a.taikyti_nustatymus(dict(nn, egles=False, vejas=8))
arti = blogi = be_ribos = 0
for i in range(30 * 8):
    laikas[0] += 1 / 30
    a._kadras()
    for f in a.snaiges:
        c = int(f[sn.SX] // S)
        if f[sn.SGRIMZTA] or not 0 <= c < len(a.aukstis) or f[sn.SY] < a.min_pagrindas - 150:
            continue
        if f[sn.SRIBOS]:
            arti += 1
            x0, pav = f[sn.SRIBOS]
            blogi += not x0 <= f[sn.SX] - f[sn.SDYDIS] or not f[sn.SX] + f[sn.SDYDIS] <= x0 + len(pav) * S
        else:
            be_ribos += any(0 < p - f[sn.SY] < f[sn.SDYDIS] for p in pavirsiai(f[sn.SX], max(f[sn.SDYDIS], f[sn.SSKERSMUO] // 2) + 2))
print("  OK " if arti > 50 and not blogi and not be_ribos else "  KLAIDA",
      f"snaigės (pučiant vėjui) apkerpamos naujoje vietoje [arti {arti}, senoje {blogi}, neapkirptos {be_ribos}]")
print("BAIGTA")
