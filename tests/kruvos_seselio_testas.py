"""14.15: stumiamos → paliktos valytuvo krūvos šešėlis neturi šokti. Kol krūvą stumia valytuvas (kruvu_stulpeliai),
jos šlaitas piešiamas kas 1 px su siauru šešėliu (KRUVOS_SESELIS); valytuvui nuvažiavus tie stulpeliai piešiami
3 px stulpeliais. Iki 14.15 tada šešėlis viename kadre pagilėdavo nuo ~1,5 iki 9,5 px – krūva „papilkėdavo“.
Tikrinama tikra piesti_kelia: tas pats kelio profilis piešiamas kaip stumiama ir kaip palikta krūva."""
import sys, ctypes, importlib.util, importlib.machinery
from unittest import mock
ctypes.windll = mock.MagicMock(); sys.modules["winreg"] = mock.MagicMock(); ctypes.WINFUNCTYPE = ctypes.CFUNCTYPE
byla = sys.argv[1]
spec = importlib.util.spec_from_file_location("sn", byla, loader=importlib.machinery.SourceFileLoader("sn", byla))
sn = importlib.util.module_from_spec(spec); sys.modules["sn"] = sn; spec.loader.exec_module(sn)
REZ = []
def tikrinti(pav, sal, info=""):
    REZ.append(bool(sal)); print(("  OK  " if sal else "  KLAIDA ") + pav + (f"  [{info}]" if info else ""))

SESELIS = sn.KELIO_SPALVOS[2]

class Piesejas:
    def __init__(self): self.r = []
    def staciakampis(self, x1, y1, x2, y2, sp): self.r.append((x1, y1, x2, y2, sp))

class Netikras:
    pass

def seselio_gylis(k, stumiama):
    s = Netikras()
    s.k, n = k, 120
    s.aukstis = [0.0] * n
    # krūva prieš verstuvą: plokščia viršūnė, status priekinis šlaitas į dešinę (kaip važiuojant į dešinę)
    H = 16 * k
    s.kelias = [0.0] * n
    for c in range(40, 60):
        s.kelias[c] = H
    for j, c in enumerate(range(60, 75)):
        s.kelias[c] = max(0.0, H - (j + 1) * 3 * 0.95)
    kr = set(range(40, 75)) if stumiama else set()
    s.kruvu_stulpeliai = lambda a, b: (kr, set())
    p = Piesejas()
    sn.Sniegas.piesti_kelia(s, 0, n, 1000, "#000000", p)
    gyl = {}
    for x1, y1, x2, y2, sp in p.r:
        if sp == SESELIS:
            for x in range(x1, x2):
                gyl[x] = max(gyl.get(x, 0), y2 - y1)
    return max(gyl.values(), default=0)

for k in (1.0, 1.333, 2.0):
    a, b = seselio_gylis(k, True), seselio_gylis(k, False)
    tikrinti(f"mastelis {k}: valytuvui nuvažiavus krūvos šešėlis nepagilėja (stumiama {a} px, palikta {b} px)",
             b <= a + 1, (a, b))

# 15.25: klodai ploname sniege prasideda palaipsniui (ne stačia riba) – stumiama krūva ir sniegas šalia turi tuos pačius
for k in (1.0, 1.333, 2.0):
    y = [int(1000 - sn.klodu_storis(v / 10, 5 * k) * d) for d in (0.42,) for v in range(0, int(400 * k))]
    tikrinti(f"mastelis {k}: klodo viršus kylant sniegui nešokinėja", y[0] == 1000 and max(a - b for a, b in zip(y, y[1:])) <= 1
             and max(b - a for a, b in zip(y, y[1:])) <= 0 and y[-1] == int(1000 - (int(400 * k) - 1) / 10 * 0.42))

def klodu_virsus(k, stumiama):
    s = Netikras()
    s.k, n = k, 120
    s.aukstis = [0.0] * n
    s.kelias = [9.0 * k] * n
    for j, c in enumerate(range(50, 60)):
        s.kelias[c] = 9.0 * k + (j if j < 5 else 9 - j) * k
    s.kruvu_stulpeliai = lambda a, b: (set(range(45, 65)) if stumiama else set(), set())
    p = Piesejas()
    sn.Sniegas.piesti_kelia(s, 0, n, 1000, "#000000", p)
    v = {}
    for x1, y1, x2, y2, sp in p.r:
        if sp == sn.KELIO_SPALVOS[1][0]:
            for x in range(x1, x2):
                v[x] = min(v.get(x, 1000), y1)
    return [v.get(x, 1000) for x in range(30, 330)]

for k in (1.0, 2.0):
    a, b = klodu_virsus(k, True), klodu_virsus(k, False)
    tikrinti(f"mastelis {k}: stumiamos krūvos klodai – kaip šalia ir kaip paliktos krūvos",
             max(abs(x - y) for x, y in zip(a, b)) <= 1 and max(abs(x - y) for x, y in zip(a, a[1:])) <= 1)

print(f"{sum(REZ)}/{len(REZ)}")
sys.exit(0 if all(REZ) else 1)
