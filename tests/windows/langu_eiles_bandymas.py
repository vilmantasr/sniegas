"""13.86: langų eilė TIKRAME „Windows“ – ar sniegas neuždengia sistemos iškylančių langų. Paleidžia tikrą Sniegą,
atveria „File Explorer“ langą, pele (SetCursorPos) pereina per užduočių juostą (užvedus – patarimai, miniatiūros),
dešiniuoju spusteli tuščią užduočių juostos vietą (kontekstinis meniu, uždaromas Esc) ir kiekvieną kartą tikrina,
ar kiekvienas matomas iškylantis langas yra VIRŠ sniego perdangos. Pabaigoje pelė grąžinama, atvertas langas uždaromas.
Paleisti: python langu_eiles_bandymas.py ..\\Sniegas.pyw   (~40 s; tuo metu nelieskite pelės). Ataskaita – šalia, .txt.
Pagautų 13.83 klaidą: užduočių juostos patarimas („Xaml_WindowedPopupClass“) po atvertu „File Explorer“ – po sniegu."""
import ctypes, importlib.machinery, importlib.util, subprocess, sys, time, traceback
from ctypes import wintypes
from pathlib import Path

CIA = Path(__file__).resolve().parent
BYLA = Path(sys.argv[1]).resolve()
ATASK = CIA / "langu_eiles_bandymas.txt"
ATASK.write_text("", encoding="utf-8")
def rasyti(t):
    with open(ATASK, "a", encoding="utf-8") as f:
        f.write(time.strftime("%H:%M:%S ") + t + "\n")
    print(t, flush=True)

spec = importlib.util.spec_from_file_location("sn", BYLA, loader=importlib.machinery.SourceFileLoader("sn", str(BYLA)))
sn = importlib.util.module_from_spec(spec); sys.modules["sn"] = sn; spec.loader.exec_module(sn)
u = ctypes.WinDLL("user32", use_last_error=True)
u.GetWindow.restype = wintypes.HWND; u.GetWindow.argtypes = [wintypes.HWND, ctypes.c_uint]
u.FindWindowW.restype = wintypes.HWND
GW_HWNDPREV = 3

ctypes.set_last_error(0)
mutex = sn.kernel32.CreateMutexW(None, False, "Local\\" + sn.PROGRAMOS_ID)
if ctypes.get_last_error() == 183:
    rasyti("NUTRAUKTA: jau veikia kita Sniego kopija – ją reikia išjungti"); sys.exit(2)
sn.nustatyti_dpi()
root = sn.tk.Tk(); root.withdraw()
klaidos = []
root.report_callback_exception = lambda *e: klaidos.append("".join(traceback.format_exception(*e)))
a = sn.Sniegas(root, False)
if a.__dict__.get("vartotojas_paslepe"):
    a.perjungti_rodyma()

def klase(h):
    return sn.lango_klase(h)

def virs_perdangos(h):
    """Ar h z tvarkoje aukščiau už perdangą."""
    w, n = u.GetWindow(a.perdangos_hwnd, GW_HWNDPREV), 0
    while w and n < 5000:
        if w == h: return True
        w, n = u.GetWindow(w, GW_HWNDPREV), n + 1
    return False

def iskylantys():
    rez = []
    @ctypes.WINFUNCTYPE(wintypes.BOOL, wintypes.HWND, wintypes.LPARAM)
    def cb(h, lp):
        if u.IsWindowVisible(h) and not sn.paslepta_dwm(h):
            st = sn.lango_staciakampis(h)
            if st and st[2] - st[0] > 2 and st[3] - st[1] > 2:
                try:
                    if a.sistemos_iskylantis(h) and klase(h) not in ("Shell_TrayWnd", "Shell_SecondaryTrayWnd"):
                        rez.append((h, klase(h), st))
                except Exception:
                    pass
        return True
    u.EnumWindows(cb, 0)
    return rez

blogi, matyta = [], set()
# langai, kurie jau buvo prieš bandymą (pvz. „TopLevelWindowForOverflowXamlIsland“ Windows laiko matomu visada,
# nors jis tuščias) – neskaičiuojami, nebent pasikeitė jų vieta ar dydis (tada jie tikrai atsidarė)
JAU_BUVO = {}
UZVEDUS = set()  # iškylančių langų klasės, atsiradusios užvedus pelę ant užduočių juostos
def patikra(kur):
    for h, kl, st in iskylantys():
        if JAU_BUVO.get(h) == st: continue
        if not (st[0] < a.vx + a.vw and st[2] > a.vx and st[1] < a.vy + a.vh and st[3] > a.vy): continue
        virs = virs_perdangos(h)
        if kur.startswith("pelė"):
            UZVEDUS.add(kl)
        if (h, virs) in matyta: continue
        matyta.add((h, virs))
        rasyti(f"  {kur}: „{kl}“ {st[2] - st[0]}×{st[3] - st[1]} ties ({st[0]}, {st[1]}) – "
               f"{'VIRŠ sniego' if virs else 'PO SNIEGU'}")
        if not virs:
            blogi.append((kur, kl))

pt = wintypes.POINT(); u.GetCursorPos(ctypes.byref(pt)); pradine = (pt.x, pt.y)
def pele(x, y):
    """Tikras pelės judesys (SendInput per mouse_event) – Windows 11 užduočių juosta į SetCursorPos nereaguoja."""
    sw, sh = u.GetSystemMetrics(78), u.GetSystemMetrics(79)  # virtualus ekranas
    vx, vy = u.GetSystemMetrics(76), u.GetSystemMetrics(77)
    for dx in (-3, 0):
        u.mouse_event(0x0001 | 0x8000 | 0x4000, int((x + dx - vx) * 65535 / max(1, sw - 1)),
                      int((y - vy) * 65535 / max(1, sh - 1)), 0, 0)
pries = set()
@ctypes.WINFUNCTYPE(wintypes.BOOL, wintypes.HWND, wintypes.LPARAM)
def _cab(h, lp):
    if klase(h) == "CabinetWClass": pries.add(h)
    return True
u.EnumWindows(_cab, 0)
zingsniai = []
def plan(t, f): zingsniai.append((t, f))

plan(3, lambda: (rasyti("atveriamas „File Explorer“"), subprocess.Popen(["explorer.exe", str(CIA)])))
juosta = sn.lango_staciakampis(u.FindWindowW("Shell_TrayWnd", None)) or (0, a.vh - 48, a.vw, a.vh)
y = (juosta[1] + juosta[3]) // 2
# Windows 11 programų mygtukai – juostos viduryje; einama per vidurinę pusę kas 48 px, kiekvienoje vietoje 1,4 s
taskai = list(range(juosta[0] + (juosta[2] - juosta[0]) // 4, juosta[2] - (juosta[2] - juosta[0]) // 4, 48))
plan(5.5, lambda: JAU_BUVO.update({h: st for h, kl, st in iskylantys()}))
for i, x in enumerate(taskai):
    t = 6 + i * 1.4
    plan(t, lambda x=x: pele(x, y))
    plan(t + 1.2, lambda x=x: patikra(f"pelė ({x}, {y})"))
t_meniu = 6 + len(taskai) * 1.4 + 1
def meniu():
    # dešinysis spustelėjimas tuščioje juostos vietoje (prie pat kairiojo krašto Win11 – tuščia)
    pele(juosta[0] + 8, y)
    u.mouse_event(0x0008, 0, 0, 0, 0); u.mouse_event(0x0010, 0, 0, 0, 0)
plan(t_meniu, lambda: (rasyti("užduočių juostos kontekstinis meniu"), meniu()))
plan(t_meniu + 1.5, lambda: patikra("kontekstinis meniu"))
plan(t_meniu + 2.0, lambda: (u.keybd_event(0x1B, 0, 0, 0), u.keybd_event(0x1B, 0, 2, 0)))
plan(t_meniu + 3.0, lambda: patikra("po meniu (5 s)"))
def pabaiga():
    u.SetCursorPos(*pradine)
    @ctypes.WINFUNCTYPE(wintypes.BOOL, wintypes.HWND, wintypes.LPARAM)
    def cb(h, lp):
        if klase(h) == "CabinetWClass" and h not in pries: u.PostMessageW(h, 0x0010, 0, 0)
        return True
    u.EnumWindows(cb, 0)
    rasyti(f"iškylančių langų matyta {len({h for h, _ in matyta})}, po sniegu: {len(blogi)}" +
           (f" – {sorted(set(blogi))}" if blogi else ""))
    if klaidos: rasyti("Tk KLAIDOS:\n" + "\n".join(klaidos))
    patarimu = UZVEDUS
    if blogi or klaidos:
        rez = "KLAIDA"
    elif not patarimu:
        rez = ("NEPATIKRINTA – užvedus pelę ant užduočių juostos neatsirado nė vieno patarimo ar miniatiūros "
               "(atverkite kelias programas, kad juostoje būtų mygtukų)")
    else:
        rez = "OK"
    rasyti("REZULTATAS: " + rez)
    BAIGTIS[0] = 0 if rez == "OK" else 1 if rez == "KLAIDA" else 2
    a.baigti()
plan(t_meniu + 5, pabaiga)
for t, f in zingsniai:
    root.after(int(t * 1000), f)
rasyti(f"Sniegas {sn.VERSIJA}, ekranas {a.vw}×{a.vh}, užduočių juosta {juosta}")
BAIGTIS = [2]
try:
    root.mainloop()
except Exception:
    pass
sys.exit(BAIGTIS[0])
