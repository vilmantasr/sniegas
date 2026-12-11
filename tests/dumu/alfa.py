"""13.53 (iš „Gemini“ testų): AlfaSniegas („Glotnus judėjimas“) – įjungimas/išjungimas be nutekėjimų, aštrumas, dydis,
kaukė, q ≥ 1."""
import collections
from tkinter import messagebox
for nm in ("showinfo", "showerror", "showwarning"):
    setattr(messagebox, nm, lambda *a_, **k: None)

ZK = []
sn.ZURNALAS.rasyti = lambda t, visada=False: ZK.append(t) if (t.startswith("KLAIDA") or "Traceback" in t or "IŠJUNGTAS" in t) else None
laikas = [time.perf_counter()]
sn.time.perf_counter = lambda: laikas[0]
a.kadras = lambda: None

REZ = []
def tikrinti(pav, sal, info=""):
    REZ.append(bool(sal))
    print(("  OK  " if sal else "  KLAIDA ") + pav + (f"  [{info}]" if info else ""), flush=True)

def eiti(kiek):
    for i in range(kiek):
        laikas[0] += 1 / 30
        a._kadras()
        if i % 15 == 0:
            root.update()

def gp_dib():
    c = collections.Counter(GYVI.values())
    return {k: c[k] for k in ("dib", "gp", "gpg", "gppen", "gpbr") if c[k]}

random.seed(42)
nn = dict(sn.numatytieji())
nn.update(sniego_senis=False, valytuvai=False, bumbulai=False, fejerverkai=False,
          egles=True, girliandos=True, snaiges=True, snaiges_glotnios=False, glotniu_astrumas=60)
a.taikyti_nustatymus(nn)
eiti(5)
baze_gdi = collections.Counter(GYVI.values())

# 1. Įjungimas → piešinių kūrimas → išjungimas → pakartotinis įjungimas/išjungimas (be GDI/DIB/GDI+ nutekėjimų)
a.taikyti_nustatymus(dict(a.n, snaiges_glotnios=True))
eiti(60)
tikrinti("alfa įsijungė ir sukūrė piešinių", a.alfa.veikia and len(a.alfa.kesas) > 0 and len(a.alfa.lapai) > 0,
         (a.alfa.veikia, len(a.alfa.kesas), len(a.alfa.lapai)))
tikrinti("kuriant neliko neuždarytų GDI+ pieštukų/teptukų/grafikos",
         not any(v in ("gpg", "gppen", "gpbr") for v in GYVI.values()), gp_dib())

a.taikyti_nustatymus(dict(a.n, snaiges_glotnios=False))
eiti(5)
po_isj1 = collections.Counter(GYVI.values())
tikrinti("išjungus – lapai ir ekrano buferis atlaisvinti",
         not a.alfa.veikia and not a.alfa.lapai and not a.alfa.kesas and a.alfa.bits == 0,
         (a.alfa.veikia, len(a.alfa.lapai), a.alfa.bits))

a.taikyti_nustatymus(dict(a.n, snaiges_glotnios=True))
eiti(30)
a.taikyti_nustatymus(dict(a.n, snaiges_glotnios=False))
eiti(5)
po_isj2 = collections.Counter(GYVI.values())
tikrinti("pakartotinis įjungimas/išjungimas nenutekina GDI/DIB/GDI+",
         {k: po_isj2[k] for k in ("dc", "bmp", "dib", "gp", "gpg", "gppen", "gpbr")} ==
         {k: po_isj1[k] for k in ("dc", "bmp", "dib", "gp", "gpg", "gppen", "gpbr")},
         (dict(po_isj1), dict(po_isj2)))

# 2. Aštrumo keitimas: 0 % (tiesioginis GDI+ kelias) → 90 % → 40 %
a.taikyti_nustatymus(dict(a.n, snaiges_glotnios=True, glotniu_astrumas=0))
eiti(20)
tikrinti("aštrumas 0 % (be kaukės) – kuria piešinius be klaidų",
         a.alfa.veikia and a.alfa.astrumas == 0.0 and len(a.alfa.kesas) > 0, len(a.alfa.kesas))
a.taikyti_nustatymus(dict(a.n, glotniu_astrumas=90))
eiti(20)
a.taikyti_nustatymus(dict(a.n, glotniu_astrumas=40))
eiti(20)
tikrinti("aštrumas 90 % → 40 % – persikuria be klaidų",
         a.alfa.veikia and abs(a.alfa.astrumas - 0.4) < 1e-6 and len(a.alfa.kesas) > 0, len(a.alfa.kesas))

# 3. Dydžio keitimas (pakaitalai + vėlesnis senųjų lapų atlaisvinimas) ir labai maža snaigė (q ≥ 1)
a.taikyti_nustatymus(dict(a.n, dydis=180))
eiti(15)
buvo_pk = bool(a.alfa.pakaitalai) or len(a.alfa.kesas) > 0
a.taikyti_nustatymus(dict(a.n, dydis=90))
eiti(90)  # pakankamai kadrų (>60), kad seni_lapai būtų atlaisvinti
tikrinti("dydžio keitimas – veikia su pakaitalais ir vėliau atlaisvina senus lapus",
         buvo_pk and a.alfa.veikia and not a.alfa.seni_lapai, (buvo_pk, len(a.alfa.seni_lapai)))

_kr = next(f_ for f_ in a.snaiges if f_[sn.STASKAI] is not None)
_sr0 = _kr[sn.SR]
_kr[sn.SR] = 0.01  # ekstremaliai mažas spindulys → q privalo būti ≥ 1
eiti(5)
_kr[sn.SR] = _sr0
tikrinti("labai maža snaigė (SR=0.01) – q ≥ 1 be klaidos", a.alfa.veikia and not ZK, ZK[:1])

# 4. Kaukė (kauke): tikri pikseliai buferyje – kur perdangoje ne PERMATOMA_DIB, išpjaunama (0), kur permatoma – lieka
kbuf = DIB[a.alfa.kbmp]
abuf = a.alfa.masyvas
W = a.alfa.vw
for yy in range(10, 14):
    for xx in range(10, 14):
        abuf[yy * W + xx] = 0xFFFFFFFF  # „snaigė“
# kairė pusė (2 pikseliai) – permatoma perdanga, dešinė (2 pikseliai) – nepermatomas objektas
for j in range(4):
    o = j * sn.ALFA_KAUKE
    kbuf[o + 0] = kbuf[o + 1] = sn.PERMATOMA_DIB
    kbuf[o + 2] = kbuf[o + 3] = 0x00112233
a.alfa.kauke(a.fdc, (10, 10, 14, 14))
liko_permat = all(abuf[yy * W + xx] == 0xFFFFFFFF for yy in range(10, 14) for xx in (10, 11))
ispjauta_obj = all(abuf[yy * W + xx] == 0 for yy in range(10, 14) for xx in (12, 13))
tikrinti("kaukė išpjauna snaigę už nepermatomo objekto ir palieka permatomoje vietoje",
         liko_permat and ispjauta_obj, (liko_permat, ispjauta_obj))

# 5. Galutinis naikinimas – jokių GDI/DIB/GDI+ nutekėjimų ir blogų kvietimų
a.alfa.naikinti()
po_naik = collections.Counter(GYVI.values())
tikrinti("po alfa.naikinti() neliko jokių DIB / GDI+ objektų",
         not gp_dib() and po_naik["dc"] <= baze_gdi["dc"], (gp_dib(), po_naik["dc"], baze_gdi["dc"]))
tikrinti("jokių programos, Tk ar blogų GDI/AlphaBlend klaidų",
         not ZK and not KLAIDOS and not BLOGI, (ZK[:1], KLAIDOS[:1], list(BLOGI)[:3]))

print(f"{sum(REZ)}/{len(REZ)}")
root.destroy()
