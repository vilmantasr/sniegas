# 15.32: bendra nukirpimų taisyklė – kiekvienoje matomoje vietoje, kur snaigė ar žaisliukas nukirptas, turi būti sniegas.
# Tikrinama visa programa: gūsiai, lėti kadrai, važinėja valytuvai, langai kilnojami, uždengiami, uždaromi, sniegas
# nuvalomas, kaupimasis išjungiamas. LETAI=1 – 15 kadr./s ir dvigubas greitis; BE_ATLASO=1 – be snaigių atlaso; EKRANAI – kiti monitoriai (paleisti.py).
import collections
import math
laikas = [time.perf_counter()]
sn.time.perf_counter = lambda: laikas[0]
a.kadras = lambda: None
S, LETAI = sn.STULPELIS, os.environ.get("LETAI") == "1"
BE_ATLASO = os.environ.get("BE_ATLASO") == "1"  # 15.33: snaigės piešiamos tiesiogiai, kaip didžiulės išplėstose ribose
VW, VH = a.vw, min(m[1][3] for m in sn.gauti_monitorius())
# (pirmas – viršutinis: dengia dalį antrojo; antras ir trečias išlenda už ekrano kraštų)
VIETOS = {1: (200, VH // 2, 700, VH - 100), 2: (-40, VH // 2 - 60, 560, VH - 150), 3: (VW - 420, VH // 2 + 40, VW + 60, VH - 90)}
langai = dict(VIETOS)


def enum(cb, lp):
    a.langu_sarasas.extend((h_, v, False) for h_, v in langai.items())
    return 1


SPEC["EnumWindows"] = enum
blogi, pavyzdziai, vyksta, kiek = collections.Counter(), {}, ["įprastai"], collections.Counter()


def bloga(kas, *kur):
    blogi[kas] += 1
    pavyzdziai.setdefault(kas, kur)


kadro_pradzioje, langu_pradzioje = [], {}


def pavirsiai(x):
    """Visi sniego paviršiai (y) taške x: pusnis, kelias (ir žemesnis – uždengtas) ir langai."""
    c = int(x // S)
    if 0 <= c < len(a.aukstis) and a.pagrindas[c] is not None:
        if c < len(kadro_pradzioje):  # sniegas šį kadrą nusėdo ar nugramdytas jau nukirpus – tinka ir buvęs jo aukštis
            yield a.pagrindas[c] - kadro_pradzioje[c]
        yield a.pagrindas[c] - a.aukstis[c]
        yield a.pagrindas[c] - a.kelias[c]
    for st in a.langai.values():
        c = int((x - st["l"]) // S)
        if st["l"] <= x and any(c1 <= c < c2 for c1, c2 in st["matomi"]):
            yield st["t"] - st["h"][c]
            if id(st) in langu_pradzioje:
                yield st["t"] - langu_pradzioje[id(st)][c]
        elif 0 <= c < len(st["h"]) and (x < S or x >= a.vw - S):  # ties ekrano kraštu lango juosta prasideda iki stulpelio
            yield st["t"] - st["h"][c]                           # pločio nuo jo


_juostos = sn.snaiges_juostos
paskutine, laukiama = [None], []


def juostos(ribos, kx, ky, w, h, *visos):
    paskutine[0] = (ribos, kx, ky, w, h)
    if ribos is not None and vyksta[0] != "testas":
        x0, pav = ribos
        r, paklaida = min(w, h) / 2 - 1, 6 * a.k  # per kadrą sniegas gali pakilti ar nusėsti keliais taškais
        nukirpta = False
        if not (x0 <= kx + w / 2 - r + 1 and kx + w / 2 + r - 1 <= x0 + len(pav) * S):
            bloga("ribos siauresnės už vaizdą", kx, w, x0, len(pav) * S)
        for i, p in enumerate(pav):
            x = x0 + i * S + S / 2
            q = r * r - (x - kx - w / 2) ** 2
            # (ties verstuvu sniegas tą patį kadrą jau nugramdytas – vienas 3 px stulpelis, ten pat ir pats valytuvas)
            if q <= 0 or not 0 <= x < a.vw or any(abs(e["x"] + e["kryptis"] * a.valyt_pus() - x) < 5 * S for e in a.valytuvai):
                continue
            q = math.sqrt(q)
            virsus, apacia = ky + h / 2 - q, ky + h / 2 + q
            if p < apacia - 1:
                nukirpta = True
                if not any(p - paklaida <= v <= max(p, virsus) + paklaida for v in pavirsiai(x)):
                    bloga(vyksta[0], round(x), round(p), [round(v) for v in pavirsiai(x)], w)
                    break
        kiek["nukirpta"] += nukirpta
    r_ = _juostos(ribos, kx, ky, w, h, *visos)
    laukiama[:] = [(kx + dx, ky, jw, jh) for dx, jw, jh in r_] if ribos is not None else []
    return r_


sn.snaiges_juostos = juostos


def riba_ties(px):
    """Kur šiame taškų stulpelyje turi baigtis ką tik kirptas vaizdas."""
    (x0, pav), *_ = paskutine[0]
    return int(pav[max(0, min(len(pav) - 1, (px - x0) // S))] + 0.5)


_ab, _pl = SPEC["AlphaBlend"], SPEC["Polyline"]


def alfa_piesia(d, x, y, w, h, *kiti):  # glotnios: tikras AlphaBlend stačiakampis – ne žemiau sniego
    if d == a.alfa.dc and (x, y, w, h) in laukiama:
        kiek["glotnių juostų"] += 1
        if any(y + h > riba_ties(px) for px in range(x, x + w)):
            bloga("AlphaBlend žemiau sniego", x, y, w, h)
    return _ab(d, x, y, w, h, *kiti)


def linija(dc, taskai, n):  # be atlaso: kiekviename taškų stulpelyje iškirpta lygiai nuo sniego iki vaizdo apačios
    (ox, oy), sar = kirp(dc)[-1]
    if dc == a.fdc and sar:
        kiek["iškirptų linijų"] += 1
        _, kx, ky, w, h = paskutine[0]
        virsus = {}
        for rusis, l, t, r, b in sar:
            if b != ky + h:
                bloga("ExcludeClipRect ne iki apačios", (l, t, r, b), ky + h)
            virsus.update((px, t) for px in range(l, r))
        if any(virsus.get(px, ky + h) != min(ky + h, max(ky, riba_ties(px))) for px in range(kx, kx + w)):
            bloga("ExcludeClipRect ne pagal sniegą", kx, ky, w)
        if any(not (kx <= taskai[i] + ox < kx + w and ky <= taskai[i + 1] + oy < ky + h) for i in range(0, 2 * n, 2)):
            bloga("linija išlenda už kirpimo srities", kx, ky, w)
    return _pl(dc, taskai, n)


SPEC["AlphaBlend"], SPEC["Polyline"] = alfa_piesia, linija
random.seed(7)
fps = 15 if LETAI else 30
grimzta_nuo = {}
for glotnios in (False, True):
    nn = dict(sn.numatytieji())
    nn.update(snaiges_glotnios=glotnios, vejas=5, gusiai=8, gusio_stiprumas=8, fps=fps, greitis=200 if LETAI else 100,
              zaisliuku_dingimai=[x == 3 for x in range(4)], max_aukstis=80)
    nn["tipai"] = [2 * x for x in nn["tipai"]]
    a.taikyti_nustatymus(nn)
    a.langai_judejo = True
    for i in range(fps * 24):
        s_ = i * 30 // fps % 360  # 12 s ratas
        if s_ == 0:
            vyksta[0] = "testas"  # sniegas pakeistas ranka – šio kadro nevertinam
            for c in range(len(a.aukstis)):
                a.aukstis[c] = 14 + 6 * math.sin(c / 6)
                a.kelias[c] = 6 + 5 * math.sin(c / 5)
        elif s_ == 2:
            vyksta[0] = "įprastai"
        elif s_ == 100:
            vyksta[0] = "langai perkelti"
            langai.update({h_: (v[0] + 90, v[1] + 60, v[2] + 90, v[3] + 60) for h_, v in VIETOS.items()})
        elif s_ == 160:
            vyksta[0] = "langai uždaryti"
            langai.clear()
        elif s_ == 200:
            vyksta[0] = "sniegas nuvalytas"
            a.nuvalyti()
        elif s_ == 230:
            vyksta[0] = "įprastai"
            langai.update(VIETOS)
        elif s_ == 330:
            vyksta[0] = "kaupimasis išjungtas"
            a.taikyti_nustatymus(dict(nn, kaupti_apacioje=False, kaupti_languose=False))
        elif s_ == 350:
            vyksta[0] = "įprastai"
            a.taikyti_nustatymus(dict(nn))
        if s_ in (100, 160, 230):
            a.langai_judejo = True
        laikas[0] += 1 / fps
        if BE_ATLASO:
            for _, mapa in a.snaigiu_atlasas["iprastos"].values():
                mapa.clear()
        kadro_pradzioje[:] = a.aukstis
        langu_pradzioje.clear()
        langu_pradzioje.update((id(st), list(st["h"])) for st in a.langai.values())
        a._kadras()
        if any(len(k_) != 1 for k_ in KIRP.values()):
            bloga("SaveDC be RestoreDC", {dc: len(k_) for dc, k_ in KIRP.items()})
        for f in a.snaiges:
            if f[sn.SGRIMZTA]:
                nuo = grimzta_nuo.setdefault(id(f), laikas[0])
                # (monitorių sandūroje kyšanti pusė krinta iki žemesniojo sniego)
                if laikas[0] - nuo > 2.5 and max(f[sn.SRIBOS][1]) - f[sn.SRIBA] < 60 * a.k:
                    bloga("grimzta per ilgai", round(f[sn.SX]), round(f[sn.SY]))
                if f[sn.SRIBOS] is None:
                    bloga("grimzta be ribų", round(f[sn.SX]), round(f[sn.SY]))
            else:
                grimzta_nuo.pop(id(f), None)
                if f[sn.SRIBOS] and f[sn.SRIBA] - f[sn.SY] > f[sn.SDYDIS] + 20 * a.k:
                    bloga("ribos per toli", round(f[sn.SX]), round(f[sn.SY]), round(f[sn.SRIBA]))
        for b in a.blizgesiai:
            f = b.get("snaige")
            if f is not None:
                kiek["blizgesiai"] += 1
                if f[sn.SGRIMZTA] and f[sn.SGRIMZTA] < laikas[0]:  # (nutūpus šį kadrą – užgęsta tą patį kadrą)
                    bloga("žiba po sniegu", round(f[sn.SX]), round(f[sn.SY]))
        if i % 60 == 0:
            root.update()
viso = sum(blogi.values())
# griežtai 0; tik „įprastai“ – iki 2 pavienių kadrų (sniegas nusėdo ar nugramdytas jau nukirpus)
leista = min(2, blogi["įprastai"])
kiekiai = kiek["nukirpta"] > 300 and kiek["glotnių juostų"] > 300 and (not BE_ATLASO or kiek["iškirptų linijų"] > 300)
print("  OK " if kiekiai and viso == leista else "  KLAIDA",
      f"nukirpimai (kiekviena nukirpta riba liečia sniegą) [{dict(kiek)}, blogi {viso}: {dict(blogi)}] {pavyzdziai or ''}")
# blizgesys ant snaigės 2 px virš sniego – nutūpus užgęsta
blogi_bl = uzgeso = 0
for bandymas in range(6):
    f = [f for f in a.snaiges if not f[sn.SGRIMZTA] and f[sn.SGYLIS] >= sn.GILUMO_RIBA][bandymas]
    c = len(a.aukstis) // 2 + bandymas * 9
    f[sn.SX], f[sn.SY], f[sn.SVX], f[sn.SAMP] = c * S, a.pagrindas[c] - a.aukstis[c] - 2, 0.0, 0.0
    f[sn.SRIBA], f[sn.SRIBOS] = None, None
    bl = {"x": f[sn.SX], "y": f[sn.SY], "t": 0.0, "trukme": 60.0, "forma": sn.BLIZG_FORMOS[0], "maks": sn.BLIZG_ILGIAI[0],
          "snaige": f, "sena": None, "ledas": None, "langas": None, "zeme_kel": None, "spalva": None}
    a.blizgesiai.append(bl)
    for _ in range(2 * fps):
        laikas[0] += 1 / fps
        a._kadras()
        if f[sn.SGRIMZTA]:
            laikas[0] += 1 / fps
            a._kadras()
            blogi_bl += any(b is bl for b in a.blizgesiai)
            uzgeso += 1
            break
print("  OK " if uzgeso == 6 and not blogi_bl else "  KLAIDA",
      f"nukirpimai (blizgesys) snaigei nutūpus užgęsta [nutūpė {uzgeso} iš 6, žiba {blogi_bl}]")
# prie ekrano krašto snaigė nutupia ant už jo išlendančio lango; vaizdas niekur neplatesnis už tikrinamą plotį
langai.clear()
langai[1] = (-50, 200, VW + 50, 500)
nn.update(snaiges_glotnios=False, vejas_ijungtas=False, svyravimas=0, valytuvai=False, egles=False)
a.taikyti_nustatymus(nn)
a.langai_judejo = True
for _ in range(fps):
    laikas[0] += 1 / fps
    a._kadras()
liko = []
for x in (3, VW - 4):
    lapas = next(iter(a.langai.values()))
    f = next(f for f in a.snaiges if f[sn.SDYDIS] >= 6 and not f[sn.SGRIMZTA])
    f[sn.SX], f[sn.SY], f[sn.SVX], f[sn.SAMP] = x, lapas["t"] - max(lapas["h"]) - 3, 0.0, 0.0
    f[sn.SRIBA], f[sn.SRIBOS] = None, None
    nutupo = False
    for _ in range(3 * fps):
        laikas[0] += 1 / fps
        if not nutupo:
            f[sn.SX] = x  # (likutinis vėjas nustumtų už krašto)
        a._kadras()
        nutupo = nutupo or bool(f[sn.SGRIMZTA]) and f[sn.SY] < 260
    liko += [] if nutupo else [x]
print("  OK " if not liko else "  KLAIDA", f"nukirpimai (ekrano krašte) snaigė nutupia ant už jo išlendančio lango {liko}")
platus, glotniu = [], 0
for dydis in (50, 100, 200):
    a.taikyti_nustatymus(dict(nn, dydis=dydis, tipai=[4] * len(sn.TIPAI)))
    laikas[0] += 1 / fps
    a._kadras()
    for f in a.snaiges:
        zingsnis, mapa = a.snaigiu_atlasas["iprastos"][f[sn.STIPAS]]
        l_ = mapa.get(int(f[sn.SR] / zingsnis + 0.5) if zingsnis else f[sn.SSKERSMUO])
        if l_:  # langelio pakraščiuose – po 2 tuščius taškus
            if max(l_[1], l_[0] - l_[1]) - 2 > max(f[sn.SDYDIS], f[sn.SSKERSMUO] // 2) + 2:
                platus.append((dydis, f[sn.STIPAS], l_[:2], f[sn.SDYDIS]))
    for tipas, (_, rusis, forma) in enumerate(sn.TIPAI):  # glotnios (alfa_matmenys): c = d + 2, taškai – iki d + 1
        for f in (f for f in a.snaiges if f[sn.STIPAS] == tipas):
            q = a.alfa.zingsniai[tipas]
            c, w = sn.alfa_matmenys(rusis, max(1, int(f[sn.SR] / q + 0.5)) * q, 0 if f[sn.STASKAI] is not None else f[sn.SSKERSMUO])
            glotniu += 1
            if max(c - 1, w - c - 3) > max(f[sn.SDYDIS], f[sn.SSKERSMUO] // 2) + 2:
                platus.append(("glotni", dydis, tipas, (c, w), f[sn.SDYDIS]))
print("  OK " if glotniu and not platus else "  KLAIDA", f"nukirpimai (dydžiai) visų rūšių vaizdas telpa į tikrinamą plotį {platus[:4]}")
print("BAIGTA")
