"""13.85: žurnalo tikrintuvo (irankiai/zurnalo_tikrintuvas.py) bandymai su sugalvotu žurnalu – kiekviena taisyklė
atpažįsta savo atvejį ir neklysta švariame žurnale."""
import os, sys
cia = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(cia, "irankiai"))
import zurnalo_tikrintuvas as zt
REZ = []
def tikrinti(pav, sal, info=""):
    REZ.append(bool(sal)); print(("  OK  " if sal else "  KLAIDA ") + pav + (f"  [{info}]" if info else ""))
T = "2026-12-12 14:39:52  "
SUV = T + "rodoma | kadrai 29.9/s (tikslas 30) | DWM nesukomponavo 0 iš 387 kadrų (0.0 %) | RAM 146 MB, GDI {g}, USER 400"
svarus = [SUV.format(g=520), T + "iškylantis langas „#32768“ po perdanga, bet jį dengia „CabinetWClass“ (explorer.exe) – "
          "perdanga nekeliama", SUV.format(g=523), SUV.format(g=525),
          T + "STABTELĖJIMAS: kadras pavėlavo 62 ms | nepaaiškinta (Windows / tkinter) 53 ms"]
tikrinti("švarus žurnalas – nieko", zt.tikrinti(svarus) == [], zt.tikrinti(svarus))
r = zt.tikrinti(svarus + [T + "iškylantis langas „Xaml_WindowedPopupClass“ po perdanga, bet jį dengia „CabinetWClass“ "
                          "(explorer.exe) – perdanga nekeliama"] * 3)
tikrinti("užduočių juostos patarimas po sniegu (13.83 klaida) – KLAIDA",
         any(s == "KLAIDA" and "Xaml_WindowedPopupClass" in a and "3 k." in a for s, a in r), r)
r = zt.tikrinti(svarus + [T + "STABTELĖJIMAS: kadras pavėlavo 353 ms | programos darbai tuo metu 300 ms: sąsaja: pakeista 290 ms | nepaaiškinta (Windows / tkinter) 53 ms"])
tikrinti("353 ms stabtelėjimas – KLAIDA su priežastimi", any(s == "KLAIDA" and "353" in a and "programa: sąsaja" in a for s, a in r), r)
r = zt.tikrinti(svarus + [T + "KLAIDA (tkinter): ValueError"] * 2)
tikrinti("klaidos – suskaičiuotos", any("ValueError" in a and "(2 k.)" in a for s, a in r), r)
r = zt.tikrinti([SUV.format(g=500), SUV.format(g=650), SUV.format(g=900)])
tikrinti("GDI daugėja – nuotėkio įtarimas", any("GDI" in a for s, a in r), r)
r = zt.tikrinti([T + "virš perdangos nuolat lieka langas „Foo“ – nebekeliama dėl jo"])
tikrinti("nuolat viršuje esantis langas – pastaba", any(s == "pastaba" and "Foo" in a for s, a in r), r)
print(f"{sum(REZ)}/{len(REZ)}")
sys.exit(0 if all(REZ) else 1)  # ir paleidus atskirai – kodas rodo, ar praėjo
