"""14.15: šviesa visoje programoje krinta iš viršaus kairės – kiekvieno piešinio šviesios dalys turi būti kairiau ir
aukščiau už tamsias, abiem kryptimis (į kairę pasisukęs senis, dešiniojo krašto girlianda, į kairę važiuojantis
valytuvas nėra paprastas veidrodinis atvaizdas – šešėlis lieka apačioje dešinėje).
Tikrinama: senio sniego gumulai (visos pozos, abi kryptys), galvos puošmenos su šviesiu/tamsiu tonu, konfeti tūtelė,
girliandos lemputė (3 kryptys), valytuvo verstuvas."""
import sys, ctypes, importlib.util, importlib.machinery
from unittest import mock
ctypes.windll = mock.MagicMock(); sys.modules["winreg"] = mock.MagicMock(); ctypes.WINFUNCTYPE = ctypes.CFUNCTYPE
byla = sys.argv[1]
spec = importlib.util.spec_from_file_location("sn", byla, loader=importlib.machinery.SourceFileLoader("sn", byla))
sn = importlib.util.module_from_spec(spec); sys.modules["sn"] = sn; spec.loader.exec_module(sn)
REZ = []
def tikrinti(pav, sal, info=""):
    REZ.append(bool(sal)); print(("  OK  " if sal else "  KLAIDA ") + pav + (f"  [{info}]" if info else ""))

def sviesumas(c):
    return 0.299 * int(c[1:3], 16) + 0.587 * int(c[3:5], 16) + 0.114 * int(c[5:7], 16)

def centras(t, spalvos):
    xs = [(x, y) for y, e in enumerate(t) for x, c in enumerate(e) if c in spalvos]
    if not xs:
        return None
    return sum(x for x, _ in xs) / len(xs), sum(y for _, y in xs) / len(xs)

def sviesa_is_kaires(t, sviesios, tamsios, ir_virsus=True):
    """Šviesių langelių centras kairiau (ir aukščiau) už tamsių."""
    a, b = centras(t, sviesios), centras(t, tamsios)
    if a is None or b is None:
        return True, None
    return a[0] < b[0] and (not ir_virsus or a[1] <= b[1]), (round(a[0], 2), round(a[1], 2), round(b[0], 2), round(b[1], 2))

SP = sn.SENIO_SPALVOS
# 1. senio kūnas: baltas atšvaitas (W) – viršuje kairėje, šešėlis (w) – apačioje dešinėje
blogi = []
for poza, kadras in sorted(set(sn.SENIO_KADRAI)):
    for kair in (False, True):
        t = sn.senio_tinklelis(poza, kadras, kair, 0)
        ok, info = sviesa_is_kaires(t, {SP["W"]}, {SP["w"]})
        if not ok:
            blogi.append((poza, kadras, kair, info))
tikrinti("senio gumulai: šviesa iš viršaus kairės visose pozose abiem kryptimis", not blogi, blogi[:3])

# 2. galvos puošmenos su šviesiu ir tamsiu tonu (tik puošmenos langeliai – skirtumas nuo plikos galvos)
poros = {"trys": ("B", "b"), "uogos": ("M", "m"), "gele": ("P", "p"), "gele_balta": ("W", "w"), "dazytos": ("P", "p")}
blogi = []
for puos, (sv, tm) in poros.items():
    for poza in ("stovi", "dairosi"):
        for kair in (False, True):
            a_ = sn.senio_tinklelis(poza, 0, kair, 0, 0, "plika")
            b_ = sn.senio_tinklelis(poza, 0, kair, 0, 0, puos)
            t = [[c if c != a_[y][x] else None for x, c in enumerate(e)] for y, e in enumerate(b_)]
            ok, info = sviesa_is_kaires(t, {SP[sv]}, {SP[tm]}, ir_virsus=False)
            if not ok:
                blogi.append((puos, poza, kair, info))
tikrinti("galvos puošmenos (trys, uogos, gėlės, dažytos): šviesesnis tonas kairėje", not blogi, blogi[:4])

# 3. konfeti tūtelė: šviesūs dryžiai (4, 6) – viršutinėje eilėje, šešėliniai (5, 7) – apatinėje
blogi = []
for kair in (False, True):
    for j, tuta in enumerate(sn.SENIO_TUTOS):
        t = sn.senio_tinklelis("sauna", 0, kair, 0, j)
        a, b = centras(t, {tuta[0], tuta[2]}), centras(t, {tuta[1], tuta[3]})
        if a is None or b is None or not a[1] < b[1]:
            blogi.append((kair, j, a, b))
tikrinti("konfeti tūtelė: šviesi eilė viršuje", not blogi, blogi[:3])

# 4. girliandos lemputė: šviesesni langeliai – viršuje kairėje (visos 3 kryptys, užgesusi ir degančia)
blogi = []
for tipas, kr in ((tp, k_) for tp in sn.GIRL_TIPU_RAKTAI for k_ in ("zemyn", "desinen", "kairen")):  # 15.22: ir formos
    for lygis in (0, sn.GIRL_LYGIAI - 1):
        t = sn.girliandos_lemputes_tinklelis(0, lygis, kr, 0, tipas)
        stiklas = [c for e in t for c in e if c and c != sn.GIRL_LAIDAS]
        sv = sorted(stiklas, key=sviesumas)
        n = len(sv) // 4
        tamsus, sviesus = set(sv[:n]), set(sv[-n:])
        ok, info = sviesa_is_kaires(t, sviesus - tamsus, tamsus - sviesus)
        if not ok:
            blogi.append((tipas, kr, lygis, info))
tikrinti("girliandos lemputė: šviesa iš viršaus kairės (žemyn, dešinėn, kairėn)", not blogi, blogi)

# 5. valytuvo verstuvas: kiekvienoje eilutėje kairysis langelis šviesesnis (abiem važiavimo kryptimis)
blogi = []
for kair in (False, True):
    for korp in range(len(sn.VALYT_KORPUSAI)):
        t = sn.valytuvo_tinklelis(0, kair, 0, korp)
        Y, y = sn.VALYT_KORPUSAI[korp]
        stulp = range(0, 3) if kair else range(len(t[0]) - 3, len(t[0]))  # verstuvas – priekyje
        for r, e in enumerate(t):
            ls = [(x, e[x]) for x in stulp if e[x] in (Y, y)]
            if len(ls) == 2 and ls[1][0] == ls[0][0] + 1 and sviesumas(ls[0][1]) < sviesumas(ls[1][1]):
                blogi.append((kair, korp, r))
tikrinti("valytuvo verstuvas: šviesesnė kairė pusė abiem kryptimis", not blogi, blogi[:4])

print(f"{sum(REZ)}/{len(REZ)}")
sys.exit(0 if all(REZ) else 1)
