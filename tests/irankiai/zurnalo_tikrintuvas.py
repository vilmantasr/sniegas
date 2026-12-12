"""13.85: diagnostikos žurnalo (sniegas_diagnostika.log) tikrintuvas – randa tai, ko Linux testai nepagauna, nes vyksta
tik tikrame „Windows“: iškylantys langai, likę po sniegu, ilgi stabtelėjimai, klaidos, nuotėkiai, nesukomponuoti kadrai.
Naudojimas: python zurnalo_tikrintuvas.py sniegas_diagnostika.log [Sniegas.pyw]
(su .pyw – PAKELIAMI_PATARIMAI paimami iš jos). Grąžina 1, jei rasta kas nors rimta."""
import re, sys
from collections import Counter

PAKELIAMI = {"Xaml_WindowedPopupClass", "tooltips_class32"}
STABT_RIBA = 150  # ms – ilgiau naudotojas pastebi trūkčiojimą


def tikrinti(eilutes, pakeliami=PAKELIAMI):
    """Grąžina [(sunkumas, aprašymas)] – sunkumas „KLAIDA“ arba „pastaba“."""
    rez = []
    po_sniegu = Counter()
    stabt, klaidos, nuolat, gdi, user, kadrai, dwm, ram = [], [], Counter(), [], [], [], [], []
    for e in eilutes:
        m = re.search(r"iškylantis langas „([^“]+)“ po perdanga, bet jį dengia „([^“]+)“", e)
        if m and m.group(1) in pakeliami:
            po_sniegu[(m.group(1), m.group(2))] += 1
        m = re.search(r"STABTELĖJIMAS: kadras pavėlavo (\d+) ms(.*)", e)
        if m and int(m.group(1)) >= STABT_RIBA:
            # priežastis – didesnė iš „programos darbai … N ms: …“ ir „nepaaiškinta (Windows / tkinter) N ms“
            darb = re.search(r"programos darbai tuo metu (\d+) ms: ([^|]*)", m.group(2))
            nep = re.search(r"nepaaiškinta \(Windows / tkinter\) (\d+) ms", m.group(2))
            if darb and (not nep or int(darb.group(1)) >= int(nep.group(1))):
                priez = "programa: " + darb.group(2).strip()
            else:
                priez = f"Windows / tkinter {nep.group(1)} ms" if nep else ""
            stabt.append((int(m.group(1)), priez[:100]))
        if re.search(r"\bKLAIDA\b", e) and "Traceback" not in e:
            klaidos.append(e.strip()[20:140].strip())
        m = re.search(r"nuolat lieka langas „([^“]+)“", e)
        if m:
            nuolat[m.group(1)] += 1
        m = re.search(r"RAM (\d+) MB", e)
        if m:
            ram.append(int(m.group(1)))
        m = re.search(r"GDI (\d+), USER (\d+)", e)
        if m:
            gdi.append(int(m.group(1))); user.append(int(m.group(2)))
        m = re.search(r"kadrai ([\d.]+)/s \(tikslas (\d+)\)", e)
        if m and e.split()[2:3] == ["rodoma"]:
            kadrai.append((float(m.group(1)), int(m.group(2))))
        m = re.search(r"DWM nesukomponavo (\d+) iš (\d+)", e)
        if m and int(m.group(2)):
            dwm.append(int(m.group(1)) / int(m.group(2)))
    for (kl, deng), n in po_sniegu.items():
        rez.append(("KLAIDA", f"užduočių juostos patarimas „{kl}“ liko po sniegu {n} k. (jį „dengė“ „{deng}“) – "
                              f"perdanga jį uždengia"))
    for kl, n in nuolat.items():
        rez.append(("pastaba", f"virš perdangos nuolat lieka „{kl}“ ({n} k.) – sniegas gali būti po juo"))
    if stabt:
        stabt.sort(reverse=True)
        rez.append(("KLAIDA" if stabt[0][0] >= 300 else "pastaba",
                    f"stabtelėjimų ≥ {STABT_RIBA} ms: {len(stabt)}, ilgiausias {stabt[0][0]} ms ({stabt[0][1]})"))
    for k in Counter(klaidos).most_common(5):
        rez.append(("KLAIDA", f"{k[0]} ({k[1]} k.)"))
    if len(gdi) >= 3 and (gdi[-1] - gdi[0] > max(100, gdi[0] * 0.2) or user[-1] - user[0] > max(100, user[0] * 0.2)):
        rez.append(("KLAIDA", f"GDI / USER objektų daugėja: GDI {gdi[0]} → {gdi[-1]}, USER {user[0]} → {user[-1]} "
                              f"(nuotėkis?)"))
    if len(ram) >= 3 and max(ram) - ram[0] > 100:  # 13.86: 102 → 320 MB per 10 min ilgajame bandyme
        rez.append(("pastaba", f"atmintis augo: RAM {ram[0]} → {max(ram)} MB (pabaigoje {ram[-1]} MB)"))
    leti = [k for k, t in kadrai if k < 0.9 * t]
    if kadrai and len(leti) > len(kadrai) / 4:
        rez.append(("pastaba", f"kadrų per mažai {len(leti)} iš {len(kadrai)} suvestinių (pvz. "
                               f"{min(k for k, _ in kadrai):.1f}/s, tikslas {kadrai[0][1]})"))
    if dwm and max(dwm) > 0.01:
        rez.append(("pastaba", f"DWM nesukomponavo iki {max(dwm) * 100:.1f} % kadrų"))
    return rez


def main():
    if len(sys.argv) < 2:
        print(__doc__); return 2
    pakeliami = PAKELIAMI
    if len(sys.argv) > 2:
        m = re.search(r"^PAKELIAMI_PATARIMAI = \{([^}]*)\}", open(sys.argv[2], encoding="utf-8").read(), re.M)
        if m:
            pakeliami = set(re.findall(r'"([^"]+)"', m.group(1)))
    eil = open(sys.argv[1], encoding="utf-8", errors="replace").read().splitlines()
    rez = tikrinti(eil, pakeliami)
    print(f"Žurnalas: {sys.argv[1]} ({len(eil)} eil.)")
    for s, a in rez:
        print(f"  {s.upper():8} {a}")
    if not rez:
        print("  nieko įtartino")
    return 1 if any(s == "KLAIDA" for s, _ in rez) else 0


if __name__ == "__main__":
    sys.exit(main())
