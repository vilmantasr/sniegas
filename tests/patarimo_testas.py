"""13.84: Windows 11 užduočių juostos patarimas (Xaml_WindowedPopupClass) z tvarkoje po atvertu „File Explorer“ langu
(tas pats explorer.exe procesas) – turi būti pakeltas virš perdangos, ne paliktas po ja. Ir: virš patarimo – darbalaukis
(nerodomas patarimas) – nieko nedaroma; patarimas virš kitos programos lango (ne patarimas) – kaip anksčiau, nekeliamas."""
import sys, ctypes, importlib.util, importlib.machinery
from unittest import mock
ctypes.windll = mock.MagicMock(); sys.modules["winreg"] = mock.MagicMock(); ctypes.WINFUNCTYPE = ctypes.CFUNCTYPE
byla = sys.argv[1]
spec = importlib.util.spec_from_file_location("sn", byla, loader=importlib.machinery.SourceFileLoader("sn", byla))
sn = importlib.util.module_from_spec(spec); sys.modules["sn"] = sn; spec.loader.exec_module(sn)
REZ = []
def tikrinti(pav, sal, info=""):
    REZ.append(bool(sal)); print(("  OK  " if sal else "  KLAIDA ") + pav + (f"  [{info}]" if info else ""))
class B(sn.Sniegas):
    def __init__(s): s.n = sn.numatytieji()
    def __getattr__(s, k):
        if k.startswith("__"): raise AttributeError(k)
        m = mock.MagicMock(name=k); object.__setattr__(s, k, m); return m
sn.ZURNALAS.ijungtas = False
if not hasattr(sn, "HWND_TOPMOST"): sn.HWND_TOPMOST = -1
PATARIMAS, NARSYKLE, PERDANGA, DARBALAUKIS = 99, 50, 10, 30
EXPLORER = 4242

def scena(tvarka, klases, patarimo_klase="Xaml_WindowedPopupClass"):
    """tvarka – langai nuo patarimo aukštyn (GW_HWNDPREV)."""
    swp = []
    a = B(); a.rodoma = True; a.perdangos_hwnd = PERDANGA; a.senio_hwnd = set(); a.seniai = []
    a.vx, a.vy, a.vw, a.vh = 0, 0, 2560, 1440
    a.alfa_hwnd = lambda: []
    a.dengia_perdanga = lambda ph, h: ("", "")
    u = mock.MagicMock()
    u.GetAncestor = lambda h, f: h
    u.IsWindowVisible = lambda h: True
    sek = {tvarka[i]: tvarka[i + 1] for i in range(len(tvarka) - 1)}
    u.GetWindow = lambda h, k: sek.get(h, 0)
    u.SetWindowPos = lambda *x: swp.append(x)
    def pid(h, p): p._obj.value = os.getpid() if h == PERDANGA else EXPLORER if h in (PATARIMAS, NARSYKLE, DARBALAUKIS) else 777
    u.GetWindowThreadProcessId = pid
    sn.user32 = u
    sn.paslepta_dwm = lambda h: False
    sn.lango_staciakampis = lambda h: (70, 1347, 191, 1388) if h == PATARIMAS else (41, 577, 1498, 1400)
    kl = dict(klases); kl[PATARIMAS] = patarimo_klase
    sn.lango_klase = lambda h: kl.get(h, "?")
    sn.GetWindowLong = lambda h, i: (sn.WS_CAPTION if h == NARSYKLE and i == sn.GWL_STYLE else
                                     sn.WS_POPUP if h == PATARIMAS and i == sn.GWL_STYLE else 0)
    sn.proceso_vardas = lambda p: "explorer.exe"
    a.po_iskylancio(PATARIMAS)
    return swp
import os
swp = scena([PATARIMAS, NARSYKLE, PERDANGA], {NARSYKLE: "CabinetWClass", PERDANGA: "TkTopLevel"})
tikrinti("patarimas po „File Explorer“ langu – pakeltas „visada viršuje“",
         any(x[0] == PATARIMAS and x[1] == sn.HWND_TOPMOST for x in swp), swp)
tikrinti("…perdanga nejudinama", not any(x[0] == PERDANGA for x in swp), swp)
swp = scena([PATARIMAS, DARBALAUKIS, NARSYKLE, PERDANGA], {DARBALAUKIS: "Progman", NARSYKLE: "CabinetWClass"})
tikrinti("patarimas už darbalaukio (nerodomas) – nieko nedaroma", not swp, swp)
swp = scena([PATARIMAS, NARSYKLE, PERDANGA], {NARSYKLE: "CabinetWClass"}, patarimo_klase="#32768")
tikrinti("kitas iškylantis (meniu) po „File Explorer“ – kaip anksčiau, nieko", not swp, swp)
swp = scena([PATARIMAS, PERDANGA], {})
tikrinti("patarimas tiesiai po perdanga – pakeltas (kaip anksčiau)",
         any(x[0] == PATARIMAS and x[1] == sn.HWND_TOPMOST for x in swp), swp)
print(f"{sum(REZ)}/{len(REZ)}")
sys.exit(0 if all(REZ) else 1)  # ir paleidus atskirai – kodas rodo, ar praėjo
