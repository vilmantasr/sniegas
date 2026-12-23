"""15.11: perdanga grąžinama „visada viršuje“ ir tada, kai Windows paprastą SetWindowPos tyliai atmeta (15.10 žurnalas:
po „Chrome“ iškylančio langelio sniegas liko už langų), o įprastas kitos programos langelis jos išvis nenuleidžia."""
import os
from unittest import mock
from _pagalba import Tikrintojas, baze, uzkrauti

sn = uzkrauti()
t = Tikrintojas()
sn.HWND_TOPMOST = V = "viršuje"
sn.HWND_NE_VIRSUJE = NV = "ne viršuje"
PH, ALFA, LANGELIS = 10, 11, 99


def programa(veikia, alfa=False):
    """veikia(vieta, būsena) – ar Windows šį SetWindowPos įvykdo."""
    b = {"virsuje": set(), "matoma": True, "ankstesne": None, "kvietimai": [], "slepta": 0}

    def swp(h, vieta, *_):
        b["kvietimai"].append((h, vieta))
        if vieta == V and veikia(b):
            b["virsuje"].add(h)
        elif vieta != V:
            b["virsuje"] -= {PH, ALFA}  # ir savininkės, ir priklausomi langai
        b["ankstesne"] = vieta
        return 1

    def rodyti(h, kaip):
        b["matoma"] = kaip != 0
        b["slepta"] += kaip == 0
    u = mock.MagicMock()
    u.SetWindowPos, u.ShowWindow = swp, rodyti
    u.GetAncestor, u.IsWindowVisible = (lambda h, f: h), (lambda h: True)
    u.GetWindow = lambda h, k: PH if h == LANGELIS else 0
    u.GetWindowThreadProcessId = lambda h, p: setattr(p._obj, "value", os.getpid() if h == PH else 777)
    sn.user32 = u
    sn.GetWindowLong = lambda h, i: sn.WS_EX_TOPMOST if i == sn.GWL_EXSTYLE and h in b["virsuje"] else 0
    sn.paslepta_dwm = lambda h: False
    sn.lango_staciakampis = lambda h: (2098, 76, 2432, 230)
    sn.ZURNALAS = mock.MagicMock()
    a = baze(sn)(rodoma=True, perdangos_hwnd=PH, seniai=[], senio_hwnd=set(), nuleista_po=None, nepakilo=0,
                 vx=0, vy=0, vw=2560, vh=1440, seniai_nuleisti=False)
    a.alfa_hwnd = lambda: [ALFA] if alfa else []
    a.kas_nors_virs_perdangos = lambda: None
    return a, b


a, b = programa(lambda b: True, alfa=True)
a.kelti_perdanga()
t.tikrinti("įprastai – vienas kėlimas, be mirgėjimo", b["virsuje"] == {PH, ALFA} and len(b["kvietimai"]) == 2 and not b["slepta"])
a, b = programa(lambda b: b["ankstesne"] in (NV, V) and NV in [v for _, v in b["kvietimai"]], alfa=True)
a.kelti_perdanga()
t.tikrinti("atmetus – pakeliama per įprastus langus (ir glotnių snaigių langas)", b["virsuje"] == {PH, ALFA} and not b["slepta"],
           b["virsuje"])
a, b = programa(lambda b: not b["matoma"])
a.kelti_perdanga()
t.tikrinti("pirmą kartą nepavykus – dar neslepiama", not b["slepta"] and PH not in b["virsuje"])
a.kelti_perdanga()
t.tikrinti("antrą – paslėpus ir parodžius", PH in b["virsuje"] and b["matoma"] and a.nepakilo == 0)
a, b = programa(lambda b: False)
for _ in range(60):  # 2 min.
    a.kelti_perdanga()
t.tikrinti("niekaip nepavykstant – mirksi ne dažniau kaip kas minutę, žurnalas neužverčiamas",
           b["slepta"] <= 2 and b["matoma"] and sn.ZURNALAS.rasyti.call_count <= 3, (b["slepta"], sn.ZURNALAS.rasyti.call_count))
# 15.12: pakilus kitu keliu (taikyti_stilius) – langai virš perdangos vėl tikrinami
a, b = programa(lambda b: False)
a.kelti_perdanga()
tikrinta = []
a.kas_nors_virs_perdangos = lambda: tikrinta.append(1)
a.kelti_perdanga()
t.tikrinti("kol nepakilo – langai virš jos nekaltinami", not tikrinta)
b["virsuje"].add(PH)
a.kelti_perdanga()
t.tikrinti("pakilus kitur – langai virš perdangos vėl tikrinami", tikrinta and a.nepakilo == 0, (tikrinta, a.nepakilo))
a.nepakilo, a.nuleista_po = 1, LANGELIS
b["virsuje"].clear()
a.kelti_perdanga()
t.tikrinti("sąmoningai pakišta po meniu – irgi tikrinami", len(tikrinta) == 2, tikrinta)
a, b = programa(lambda b: b["matoma"] and b["slepta"])
a.kelti_perdanga(); a.kelti_perdanga()
t.tikrinti("tik parodytai priėmus „visada viršuje“ – pavyksta", PH in b["virsuje"] and a.nepakilo == 0, a.nepakilo)
for pav, klase, procesas, nuleidzia in (("„Chrome“ langelis", "Chrome_WidgetWin_1", "chrome.exe", False),
                                        ("sistemos meniu", "XamlIsland", "explorer.exe", True)):
    a, b = programa(lambda b: True)
    b["virsuje"].add(PH)
    a.sistemos_iskylantis = lambda h: True
    a.dengia_perdanga = lambda ph, h: ("", "")
    sn.lango_klase, sn.proceso_vardas = (lambda h: klase), (lambda p: procesas)
    a.po_iskylancio(LANGELIS)
    t.tikrinti(f"{pav}: perdanga {'nuleidžiama' if nuleidzia else 'nejudinama'}", (PH not in b["virsuje"]) == nuleidzia)
t.baigti()
