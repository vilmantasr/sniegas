"""13.85: ekrano senis apsisukęs – tikslus veidrodinis atvaizdas (akys nepasikeičia) visiems ekranams (1080p … 4K,
taip pat 1200 ir 1600 aukščio) ir visiems dydžiams 1–5, ir „skirtingo dydžio“ priedams (+1, +2). Tikrinamas tas pats
langelių kraštų skaičiavimas (senio_X), kuriuo piešiama senių juosta. Iki 13.53 4K ekrane apsisukus akis pasikeisdavo."""
import sys, ctypes, importlib.util, importlib.machinery
from unittest import mock
ctypes.windll = mock.MagicMock(); sys.modules["winreg"] = mock.MagicMock(); ctypes.WINFUNCTYPE = ctypes.CFUNCTYPE
byla = sys.argv[1]
spec = importlib.util.spec_from_file_location("sn", byla, loader=importlib.machinery.SourceFileLoader("sn", byla))
sn = importlib.util.module_from_spec(spec); sys.modules["sn"] = sn; spec.loader.exec_module(sn)
REZ = []
def tikrinti(pav, sal, info=""):
    REZ.append(bool(sal)); print(("  OK  " if sal else "  KLAIDA ") + pav + (f"  [{info}]" if info else ""))

def vaizdas(poza, kadras, kaire, Ps):
    t = sn.senio_tinklelis(poza, kadras, kaire, 0)
    X = sn.senio_X(poza, kadras, kaire, Ps) if hasattr(sn, "senio_X") else \
        sn.senio_x(sn.senio_poslinkis(poza, kadras), kaire, Ps)  # iki 13.53
    px = {}
    for r, eil in enumerate(t):
        y1, y2 = round(r * Ps), round((r + 1) * Ps)
        for c, sp in enumerate(eil):
            if sp is None: continue
            for x in range(X(c, r), X(c + 1, r)):
                for y in range(y1, y2): px[(x, y)] = sp
    return px

def veidrodis(px):
    a, b = min(x for x, _ in px), max(x for x, _ in px)
    return {(a + b - x, y): s for (x, y), s in px.items()}

def lygiuoti(px):
    a = min(x for x, _ in px)
    return {(x - a, y): s for (x, y), s in px.items()}

kadrai = sorted({(p, k) for p, k in sn.SENIO_KADRAI})
for aukstis in (1080, 1200, 1440, 1600, 2160):
    k = max(1.0, aukstis / 1080)
    P = max(2, int(round(2.4 * k)))
    blogi, akys = [], []
    for lyg in range(1, 6):
        for priedas in (0, 1, 2):
            Ps = sn.senio_lygio_Ps(P, lyg) + priedas
            for poza, kadras in kadrai:
                d, kr = vaizdas(poza, kadras, False, Ps), vaizdas(poza, kadras, True, Ps)
                if not d: continue
                if lygiuoti(veidrodis(d)) != lygiuoti(kr):
                    blogi.append((lyg, priedas, poza, kadras))
                # abi akys vienodo pločio (kitaip apsisukus „didesnė“ akis persikelia į kitą pusę – iki 13.53 4K)
                K = sn.SENIO_SPALVOS["K"]
                t = sn.senio_tinklelis(poza, kadras, False, 0)
                X = sn.senio_X(poza, kadras, False, Ps) if hasattr(sn, "senio_X") else \
                    sn.senio_x(sn.senio_poslinkis(poza, kadras), False, Ps)
                for r, eil in enumerate(t):
                    cs = [c for c, v in enumerate(eil) if v == K]
                    if len(cs) == 2 and cs[1] - cs[0] > 1:
                        w = [X(c + 1, r) - X(c, r) for c in cs]
                        if w[0] != w[1]:
                            akys.append((lyg, priedas, tuple(w)))
                        break
    tikrinti(f"{aukstis} p ekranas (P {P}): visi kadrai apsisukus – veidrodiniai", not blogi,
             f"{len(blogi)} blogų, pvz. {blogi[:3]}")
    tikrinti(f"{aukstis} p ekranas (P {P}): abi akys vienodo pločio", not akys,
             f"{len(akys)} kadrų, pvz. (dydis, priedas, pločiai) {sorted(set(map(str, akys)))[:3]}")
print(f"{sum(REZ)}/{len(REZ)}")
sys.exit(0 if all(REZ) else 1)
