"""12.46: žaisliuko kilputė, senio mirksėjimas (visose pozose), pakelto senio burna."""
import sys, ctypes, importlib.util, importlib.machinery
from unittest import mock
ctypes.windll = mock.MagicMock(); sys.modules["winreg"] = mock.MagicMock(); ctypes.WINFUNCTYPE = ctypes.CFUNCTYPE
byla = sys.argv[1]
spec = importlib.util.spec_from_file_location("sn", byla, loader=importlib.machinery.SourceFileLoader("sn", byla))
sn = importlib.util.module_from_spec(spec); sys.modules["sn"] = sn; spec.loader.exec_module(sn)
REZ = []
def tikrinti(pav, sal, info=""):
    REZ.append(bool(sal)); print(("  OK  " if sal else "  KLAIDA ") + pav + (f"  [{info}]" if info else ""))
def langeliai(g): return sum(c is not None for e in g for c in e)
# kilputė – visuose sukimosi kadruose, visų dydžių, ir tinklelis vienodo dydžio su mažėjančiais ir tirpimo kadrais
truksta = []
for R in range(3, 31):
    for k in range(sn.ZAISLIUKU_KADRAI):
        su = sn.zaisliuko_tinklelis(R, 0, "juosta", k, kilpute=True)
        be = sn.zaisliuko_tinklelis(R, 0, "juosta", k, sn.zaisliuko_krastine(R))
        prideta = langeliai(su) - langeliai(be)
        if not (prideta == 1 if sn.zaisliuko_kepures_dydis(R) == 2 else 5 <= prideta <= 6):  # 13.73: didelei – „Π“
            truksta.append((R, k))
tikrinti("kilputė – 1 langelis (13.73: didelei kepurėlei „Π“) visuose kadruose (R 3–30)", not truksta, truksta[:5])
R = 6
n = sn.zaisliuko_krastine(R)
tikrinti("kadrų tinkleliai vienodo dydžio", {len(sn.zaisliuko_tinklelis(R, 0, "juosta", 0, kilpute=True)),
                                             len(sn.zaisliuko_tinklelis(2, 0, "juosta", 0, n, True)),
                                             len(sn.tirpimo_tinklelis(R, 0, "juosta", 0)), n} == {n})
tikrinti("nustatymų paveikslėliai – be kilputės (telpa į 32 px)", len(sn.zaisliuko_tinklelis(5, 0, "juosta", 0)) * 2 <= 32)
# mirksėjimas – visose pozose ir kryptyse užmerkiamos abi akys (2 langeliai); drebantis (13.10) – jau užsimerkęs
blogi = [(p, k, i) for p, k in sn.SENIO_KADRAI for i in (False, True)
         if len(sn.senio_mirksnio_langeliai(p, k, i)) != (0 if p.startswith("dreba") else 2)]
tikrinti("mirksi visose pozose", not blogi, blogi[:5])
s_ = {}
import time
n_mirk = 0
t0 = time.monotonic()
with mock.patch.object(sn.time, "monotonic") as m:
    for i in range(2000):
        m.return_value = t0 + i * 0.01
        n_mirk += sn.senio_mirksi(s_)
tikrinti("sumirksi retai ir trumpai (20 s – 2–5 kartai × ~12 kadrų)", 12 <= n_mirk <= 70, n_mirk)
# pakelto senio burna – ne kontūro eilutėje (matosi)
K = sn.SENIO_SPALVOS["K"]
g = sn.senio_tinklelis("kabo", 0, False)
tikrinti("pakelto senio burna – 2 langeliai", sum(r[11] == K for r in g[20:24]) == 2)
# 13.11: šaliko storis (nustatymas) ir juosta per pečius – rankų priekyje (mojuojant nemirga kraštinis langelis)
salikas = set(sn.SENIO_SALIKAI[0][:2]) | {sn._maisyti(sn.SENIO_SALIKAI[0][0], "#ffffff", 0.4)}
def saliko_langeliai(p, k, i=False):
    return {(x, y) for y, r in enumerate(sn.senio_tinklelis(p, k, i)) for x, v in enumerate(r) if v in salikas}
for storas in (True, False):
    sn.senio_saliko_storis(storas)
    for kryptis in (False, True):
        juostos = [{c for c in saliko_langeliai(p, k, kryptis) if c[1] in (23, 24)} for p, k in sn.SENIO_MOSIKAVIMAS]
        tikrinti(f"slystant juosta nemirga (storas={storas}, i_kaire={kryptis})", all(j == juostos[0] for j in juostos),
                 [len(j) for j in juostos])
sn.senio_saliko_storis(True)
storo = len(saliko_langeliai("stovi", 0))
tikrinti("talpykla išvaloma: plonas ≠ storas", sn.senio_saliko_storis(False) and len(saliko_langeliai("stovi", 0)) < storo)
tikrinti("tas pats storis – talpyklos neliečiamos", not sn.senio_saliko_storis(False))
sn.senio_saliko_storis(True)
tikrinti("vėl storas – kaip pradžioje", len(saliko_langeliai("stovi", 0)) == storo)
# 13.11: drebant slenka visa galva su smakru – kiekviena eilutė iki senio_poslinkis ribos, žemiau – ne
g0, g1 = sn.senio_tinklelis("dreba", 0, False), sn.senio_tinklelis("dreba", 1, False)
def paslinkta(y):
    return all((g0[y][x - 2] if 0 <= x - 2 < sn.SENIO_W else None) == g1[y][x] for x in range(sn.SENIO_W)) \
        and any(g0[y])
riba = sn.senio_poslinkis("dreba", 0)[0]
tikrinti("dreba: paslenkamos eilutės sutampa su senio_poslinkis riba", paslinkta(riba) and not paslinkta(riba + 1),
         (riba, [y for y in range(sn.SENIO_H) if paslinkta(y)][-1:]))
print(f"{sum(REZ)}/{len(REZ)}")
sys.exit(0 if all(REZ) else 1)
