"""13.41 (+ 13.47): tikro Sniegas._kadras() sinchronizacijos su ekranu (VSync) testas – dt, ankstyvas/vėlyvas pabudimas, diagnostika."""
import sys, ctypes, math, random, importlib.util, importlib.machinery
from unittest import mock

ctypes.windll = mock.MagicMock()
ctypes.WinDLL = mock.MagicMock()
sys.modules["winreg"] = mock.MagicMock()
ctypes.WINFUNCTYPE = ctypes.CFUNCTYPE

byla = sys.argv[1]
spec = importlib.util.spec_from_file_location("sn", byla, loader=importlib.machinery.SourceFileLoader("sn", byla))
sn = importlib.util.module_from_spec(spec)
sys.modules["sn"] = sn
spec.loader.exec_module(sn)

REZ = []
def tikrinti(pav, sal, info=""):
    REZ.append(bool(sal))
    print(("  OK  " if sal else "  KLAIDA ") + pav + (f"  [{info}]" if info else ""))

P = 1.0 / 59.95
FAZE = sn.VSYNC_FAZE
laikas = [FAZE]
sn.time.perf_counter = lambda: laikas[0]
sn.ZURNALAS.ijungtas = False

class NetikrasRitmas:
    veikia = True
    def gauti(self):
        vb = math.floor(laikas[0] / P) * P
        self.skaitikliai = (int(round(vb / P)), int(round(vb / P)))
        return P, vb

class B(sn.Sniegas):
    def __init__(self, fps=30):
        self.n = dict(sn.numatytieji(), fps=fps)
        self.rodoma = True
        self.buferiai = True
        self.langai_judejo = False
        self.pilnas_perpiesimas = False
        self.vsync_periodas = P
        self.vsync_kas = max(1, round((1.0 / fps) / P))
        self.paskutinis = FAZE
        self.kitas_kadras = FAZE + self.vsync_kas * P
        self._tikras_paskutinis = FAZE
        self.ekrano_ritmas = NetikrasRitmas()
        self.root = mock.MagicMock()
        self.g = mock.MagicMock()
        self._kitu_darbai = []
        self._sasajos_veiksmas = None
        self._gc_ms = 0.0
        self._ivykiai_n = self._ivykiai_ms = self._zinutes_n = self._zinutes_ms = 0
        self._ekrano_ms = self._atstatymo_ms = self._statinio_ms = 0.0
        self._ekrano_kv = self._atst_kiekis = 0
        self._atst_pilnas = False
        self.b_fizika = self.b_buferis = self.b_atstatymas = self.b_ekranas = 0.0
        self.b_kopijos = self.kadru_skaitliklis = 0
        self.darbo_ms = 0.0
        self.diag_nulis()
        self.dts = []
        self.klaidos_gauta = []

    def zingsnis(self, dt, t):
        self.dts.append(dt)
        laikas[0] += 0.002  # ~2 ms fizika + piešimas

    def piesti(self):
        pass

    def klaida(self, e):
        self.klaidos_gauta.append(e)

# 1. Pavėlavęs pabudimas (+10 ms < 0.75*P), dar spėjantis į vblank: dt = 2*P, be šuolio ir be praleisto atnaujinimo
a = B(fps=30)
k0 = a.kitas_kadras
laikas[0] = k0 + 0.010
a._kadras()
k1 = a.kitas_kadras
laikas[0] = k1 + 0.0005  # kitas kadras – laiku
a._kadras()
k2 = a.kitas_kadras
tikrinti("be klaidų", not a.klaidos_gauta, a.klaidos_gauta)
tikrinti("pavėlavus +10 ms – abu kadrai gauna dt = 2·P (be 3P / 1P šuolio)",
         all(abs(d - 2 * P) < 1e-6 for d in a.dts), [round(d / P, 2) for d in a.dts])
tikrinti("pavėlavus +10 ms – kitas atnaujinimas nepraleistas",
         abs((k1 - k0) - 2 * P) < 1e-6 and abs((k2 - k1) - 2 * P) < 1e-6,
         (round((k1 - k0) / P, 2), round((k2 - k1) / P, 2)))
tikrinti("diagnostikos tolygumas vis tiek mato tikrąjį ±10 ms vėlavimą",
         a.d_nuokr_n == 2 and math.sqrt(a.d_nuokr_kv / a.d_nuokr_n) > 8.0,
         round(math.sqrt(a.d_nuokr_kv / max(1, a.d_nuokr_n)), 2))

# 2. Ankstyvas pabudimas (−0,4 ms nuo round() after kvietime): pritempiamas prie suplanuoto laiko
b = B(fps=30)
laikas[0] = b.kitas_kadras - 0.0004
k0 = b.kitas_kadras
b._kadras()
tikrinti("pabudus −0,4 ms anksčiau – dt = 2·P, kitas kadras neslysta",
         abs(b.dts[0] - 2 * P) < 1e-6 and abs((b.kitas_kadras - k0) - 2 * P) < 1e-6,
         (round(b.dts[0] / P, 3), round((b.kitas_kadras - k0) / P, 3)))

# 3. Tikras stabtelėjimas (+25 ms > P): dt atspindi realiai praleistus atnaujinimus, diagnostika fiksuoja vėluojantį kadrą
c = B(fps=30)
laikas[0] = c.kitas_kadras + 0.025
c._kadras()
tikrinti("tikrai pavėlavus (+25 ms) – dt > 2·P ir d_velu_kadrai padidėja",
         c.dts[0] > 2.5 * P and c.d_velu_kadrai >= 1,
         (round(c.dts[0] / P, 2), c.d_velu_kadrai))

# 4. 500 kadrų serija su 5 % vėlavimų (9–12 ms) ir 45 % ankstyvų (−0,4 ms) – tiesiai per tikrą _kadras()
d = B(fps=30)
rnd = random.Random(1)
praleista = 0
for _ in range(500):
    v = rnd.choice([0.0005] * 50 + [-0.0004] * 45 + [0.009, 0.0095, 0.0105, 0.011, 0.012])
    k0 = d.kitas_kadras
    laikas[0] = k0 + v
    d._kadras()
    if round((d.kitas_kadras - k0) / P) > 2:
        praleista += 1
nelygiu = sum(1 for x in d.dts if abs(x - 2 * P) > 1e-6)
tikrinti("500 kadrų (5 % vėlavimų 9–12 ms, 45 % −0,4 ms): 0 neteisingų dt, 0 praleistų atnaujinimų",
         nelygiu == 0 and praleista == 0 and not d.klaidos_gauta, (nelygiu, praleista))

# 5. Kadras pradedamas VSYNC_FAZE po atnaujinimo; tolygiai pabundant – tolygumo nuokrypis mažas
e = B(fps=30)
for _ in range(60):
    laikas[0] = e.kitas_kadras + 0.0003
    e._kadras()
tikrinti("kadras pradedamas VSYNC_FAZE po atnaujinimo", abs(e.kitas_kadras % P - min(FAZE, P * 0.15)) < 1e-6,
         round(e.kitas_kadras % P * 1000, 3))
tikrinti("tolygiai pabundant – tolygumo nuokrypis < 1 ms", math.sqrt(e.d_nuokr_kv / max(1, e.d_nuokr_n)) < 1.0,
         round(math.sqrt(e.d_nuokr_kv / max(1, e.d_nuokr_n)), 3))

# 6. Judėjimo suma = praėjęs suplanuotas laikas (su praleistu kadru per vidurį) – nei prarasta, nei pridėta
f = B(fps=30)
pradzia = f.paskutinis
for v in [0.0] * 5 + [P * 0.85] + [0.0] * 5:
    laikas[0] = f.kitas_kadras + v
    f._kadras()
tikrinti("judėjimo suma = praėjęs suplanuotas laikas", abs(sum(f.dts) - (f.paskutinis - pradzia)) < P * 0.01,
         (round(sum(f.dts) / P, 3), round((f.paskutinis - pradzia) / P, 3)))

# 7. Pabudus anksčiau nei −¼ P – vis tiek po 2 atnaujinimų, dt = 2·P
g = B(fps=30)
k0 = g.kitas_kadras
laikas[0] = k0 - P * 0.3
g._kadras()
tikrinti("pabudus −0,3 P – dt = 2·P, kitas kadras po 2 atnaujinimų",
         abs(g.dts[0] - 2 * P) < 1e-6 and abs((g.kitas_kadras - k0) - 2 * P) < 1e-6,
         (round(g.dts[0] / P, 3), round((g.kitas_kadras - k0) / P, 3)))

# 8. Be ekrano ritmo – senas būdas: vsync_periodas 0, kadras kas 1/fps
h_ = B(fps=30); h_.ekrano_ritmas = mock.MagicMock(veikia=False)
k0 = h_.kitas_kadras
for _ in range(3):
    laikas[0] = h_.kitas_kadras
    h_._kadras()
tikrinti("be ekrano ritmo: vsync_periodas 0, kadras kas 1/fps",
         h_.vsync_periodas == 0.0 and abs((h_.kitas_kadras - k0) - 3 / 30) < 1e-6,
         round((h_.kitas_kadras - k0) * 1000, 2))

print(f"{sum(REZ)}/{len(REZ)}")
sys.exit(0 if all(REZ) else 1)
