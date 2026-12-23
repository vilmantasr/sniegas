"""13.51: sniego senių ir valytuvų dydis – padėtys 1–5 vietoj %. 2-oji – lygiai buvęs 100 %, kitos – sveiki taškai,
didėja, seni % nustatymai perkeliami į artimiausią padėtį."""
import sys, ctypes, importlib.util, importlib.machinery, json, pathlib, tempfile
from unittest import mock
ctypes.windll = mock.MagicMock(); sys.modules["winreg"] = mock.MagicMock(); ctypes.WINFUNCTYPE = ctypes.CFUNCTYPE
byla = sys.argv[1]
spec = importlib.util.spec_from_file_location("sn", byla, loader=importlib.machinery.SourceFileLoader("sn", byla))
sn = importlib.util.module_from_spec(spec); sys.modules["sn"] = sn; spec.loader.exec_module(sn)
REZ = []
def tikrinti(pav, sal, info=""):
    REZ.append(bool(sal)); print(("  OK  " if sal else "  KLAIDA ") + pav + (f"  [{info}]" if info else ""))
Ps_seni = lambda P, d: max(1.0, max(P, sn.SENIO_MIN_P) * sn.SENIO_MASTELIS * d / 100)  # 13.50 formulė
Pe_seni = lambda P, d: max(1.0, max(1, int(round(P * 1.5))) * d / 100)
for P in range(1, 9):
    tikrinti(f"P={P}: 2-oji padėtis = buvęs 100 % (senis, valytuvas)",
             sn.senio_lygio_Ps(P, 2) == Ps_seni(P, 100) and sn.valytuvo_lygio_Pe(P, 2) == Pe_seni(P, 100))
    for f_, vardas in ((sn.senio_lygio_Ps, "senis"), (sn.valytuvo_lygio_Pe, "valytuvas")):
        v = [f_(P, l) for l in range(1, 6)]
        tikrinti(f"P={P} {vardas}: didėja, kitos padėtys – sveiki taškai", all(a < b for a, b in zip(v, v[1:]))
                 and all(x == int(x) for i, x in enumerate(v) if i != 1) and v[0] >= 1, v)
tikrinti("1080p seniai: 2, 2.99, 4, 5, 6", [round(sn.senio_lygio_Ps(2, l), 2) for l in range(1, 6)] == [2, 2.99, 4, 5, 6])
tikrinti("1440p seniai: 2, 3.45, 5, 6, 7", [round(sn.senio_lygio_Ps(3, l), 2) for l in range(1, 6)] == [2, 3.45, 5, 6, 7])
tikrinti("numatyta – 2-oji padėtis", sn.NUMATYTI["senio_dydis"] == 2 and sn.NUMATYTI["valytuvu_dydis"] == 2)
tikrinti("ribos 1–5 (įprastos ir išplėstos)", all(r[k] == (1, 5) for r in (sn.RIBOS, sn.RIBOS_LAISVOS)
                                                  for k in ("senio_dydis", "valytuvu_dydis")))
# 13.53: akys – vienodo pločio visuose kadruose ir dydžiuose (ir 4K numatytajame, Ps = 5,75)
K = sn.SENIO_SPALVOS["K"]; blogos = []
for P in (2, 3, 4, 5, 6):
    for l in range(1, 6):
        for d in (0, 1, -1):
            Ps = sn.senio_lygio_Ps(P, l) + d
            if Ps < 1: continue
            for poza, kd in sn.SENIO_KADRAI:
                for kr in (False, True):
                    t, X = sn.senio_tinklelis(poza, kd, kr, 0), sn.senio_X(poza, kd, kr, Ps)
                    for r_, eil in enumerate(t):
                        cs = [c for c, v in enumerate(eil) if v == K]
                        if len(cs) == 2 and cs[1] - cs[0] > 1:
                            w = [X(c + 1, r_) - X(c, r_) for c in cs]
                            if w[0] != w[1]: blogos.append((P, l, d, poza, kd, kr, w))
                            break
tikrinti("akys vienodo pločio (P 2–6, visos padėtys, ±1 skirtingo dydžio)", not blogos, blogos[:3])
class B(sn.Sniegas):
    def __init__(s): pass
sn.messagebox = mock.MagicMock()
with tempfile.TemporaryDirectory() as d:
    p = pathlib.Path(d) / "s.json"
    for proc, lyg in ((20, 1), (75, 1), (100, 2), (110, 2), (130, 3), (150, 3), (170, 4), (200, 5), (300, 5)):
        p.write_text(json.dumps({"senio_dydis": proc, "valytuvu_dydis": proc}), encoding="utf-8")
        n = B().ikelti_nustatymus(importuojama=str(p))
        tikrinti(f"senas {proc} % → padėtis {lyg}", (n["senio_dydis"], n["valytuvu_dydis"]) == (lyg, lyg),
                 (n["senio_dydis"], n["valytuvu_dydis"]))
    p.write_text(json.dumps({"senio_dydis": 4, "valytuvu_dydis": 1}), encoding="utf-8")
    n = B().ikelti_nustatymus(importuojama=str(p))
    tikrinti("nauja padėtis išlieka", (n["senio_dydis"], n["valytuvu_dydis"]) == (4, 1))
    # 13.65: girliandos – padėtys 1–8; 1 – buvęs numatytasis 60 %
    for proc, lyg in ((20, 1), (50, 1), (60, 1), (80, 2), (100, 3), (120, 4), (200, 8), (300, 8)):
        p.write_text(json.dumps({"girliandu_dydis": proc}), encoding="utf-8")
        n = B().ikelti_nustatymus(importuojama=str(p))
        tikrinti(f"girliandos: senas {proc} % → padėtis {lyg}", n["girliandu_dydis"] == lyg, n["girliandu_dydis"])
    p.write_text(json.dumps({"girliandu_dydis": 5}), encoding="utf-8")
    tikrinti("girliandos: nauja padėtis išlieka", B().ikelti_nustatymus(importuojama=str(p))["girliandu_dydis"] == 5)
tikrinti("girliandos: numatytoji padėtis = buvę 60 %", sn.numatytieji()["girliandu_dydis"] == 1
         and sn.girl_dydzio_proc(1) == 60 and len(sn.GIRL_DYDZIAI) == 8)
# 13.68: žaisliukai – padėtys 1–8; 1 – ≈ buvęs numatytasis 70 %
with tempfile.TemporaryDirectory() as d:
    p = pathlib.Path(d) / "s.json"
    for proc, lyg in ((10, 1), (40, 1), (70, 1), (80, 1), (90, 2), (100, 3), (150, 6), (200, 8)):
        p.write_text(json.dumps({"zaisliuku_dydis": proc}), encoding="utf-8")
        n = B().ikelti_nustatymus(importuojama=str(p))
        tikrinti(f"žaisliukai: senas {proc} % → padėtis {lyg}", n["zaisliuku_dydis"] == lyg, n["zaisliuku_dydis"])
    p.write_text(json.dumps({"zaisliuku_dydis": 6}), encoding="utf-8")
    tikrinti("žaisliukai: nauja padėtis išlieka", B().ikelti_nustatymus(importuojama=str(p))["zaisliuku_dydis"] == 6)
tikrinti("žaisliukai: numatytoji padėtis 1, 8 padėtys", sn.numatytieji()["zaisliuku_dydis"] == 1
         and len(sn.ZAISLIUKU_DYDZIAI) == 8 and sn.RIBOS["zaisliuku_dydis"] == (1, 8))
blogi = []
for P in range(1, 9):
    for R0 in (6, 7):
        sk = [(2 * R + 1) * Pb for Pb, R, Pf in (sn.zaisliuko_matmenys(R0, P, d) for d in sn.ZAISLIUKU_DYDZIAI)]
        tink = [sn.zaisliuko_matmenys(R0, P, d) for d in sn.ZAISLIUKU_DYDZIAI]
        if any(b <= a for a, b in zip(sk, sk[1:])) or any(Pf != Pb or R > sn.ZAISLIUKU_R_MAKS for Pb, R, Pf in tink) or len({Pb for Pb, _, _ in tink}) != 1:
            blogi.append((P, R0, sk))
tikrinti("žaisliukai: kiekviena padėtis didesnė, vienas sveikas langelis visoms padėtims, R ≤ maks. (P 1–8)", not blogi, blogi)
g = B(); g.n = sn.numatytieji(); g.P = 3
tikrinti("girliandos: numatytųjų lemputės pikselis toks pat kaip buvo", abs(g.girliandu_Pg() - 3 * 1.12 * 0.6) < 1e-9)
print(f"{sum(REZ)}/{len(REZ)}")
sys.exit(0 if all(REZ) else 1)
