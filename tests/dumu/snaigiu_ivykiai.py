# 15.32–15.34: kas nutinka grimztančiai snaigei, kai po ja dingsta sniegas, ir artimai – priešais eglę su langu už jos
# 15.32: nuvalius sniegą ar pajudinus langą nugrimztanti snaigė ore nelieka
laikas = [time.perf_counter()]
sn.time.perf_counter = lambda: laikas[0]
a.kadras = lambda: None
random.seed(5)
langai = []
SPEC["EnumWindows"] = lambda cb, lp: a.langu_sarasas.extend(langai) or 1
nn = dict(sn.numatytieji())
nn.update(sniego_senis=False, egles=False, zaisliukai=False, valytuvai=False, girliandos=False, fps=30, max_aukstis=80,
          tipai=[2 * x for x in nn["tipai"]])
a.taikyti_nustatymus(dict(nn, vejas=1))
LANGAS = (200, 300, 1734, 800)
SCENOS = {"nuvalyta": None, "langas perkeltas": [(1, (290, 360, 1824, 860), False)], "langas uždarytas": [],
          "langas uždengtas": [(2, (100, 100, 900, 900), False), (1, LANGAS, False)],
          "uždengtas, 1 px sniego": [(2, (100, 100, 900, 900), False), (1, LANGAS, False)],
          "kaupimasis išjungtas": None}


def eiti(n):
    for _ in range(n):
        laikas[0] += 1 / 30
        a._kadras()


for pav, po_to in SCENOS.items():
    langai[:] = [(1, LANGAS, False)]
    a.langai_judejo = True
    eiti(60)
    grimzta = []
    if pav == "nuvalyta":
        for c in range(len(a.aukstis)):
            a.aukstis[c] = 40.0
        for _ in range(600):  # kol kuri nors nutūps ant žemės
            grimzta = [f for f in a.snaiges if f[sn.SGRIMZTA] and f[sn.SANT][0] is None and f[sn.SY] < f[sn.SRIBA] + 3]
            if grimzta:
                break
            eiti(1)
        a.nuvalyti()
    else:
        lapas = next(iter(a.langai.values()))
        lapas["h"][:] = [1.0 if "1 px" in pav else 8.0] * len(lapas["h"])
        f = next(f for f in a.snaiges if not f[sn.SGRIMZTA] and f[sn.SGYLIS] < sn.GILUMO_RIBA and f[sn.SDYDIS] >= 5)
        for _ in range(90):
            f[sn.SX], f[sn.SVX], f[sn.SAMP] = lapas["l"] + 300, 0.0, 0.0
            if not _:
                f[sn.SY], f[sn.SRIBA], f[sn.SRIBOS] = lapas["t"] - lapas["h"][100] - 3, None, None
            eiti(1)
            if f[sn.SGRIMZTA]:
                grimzta = [f]
                break
        if po_to is None:
            a.n["kaupti_languose"] = False  # (taikyti_nustatymus sukuria naujas snaiges – nebūtų ko tikrinti)
        else:
            langai[:] = po_to
        a.langai_judejo = True
    eiti(2)  # (langai perskaitomi kadro pradžioje ar pabaigoje)
    liko = sum(bool(f[sn.SGRIMZTA]) for f in grimzta)
    print("  OK " if grimzta and not liko else "  KLAIDA", f"snaigės ({pav}) nelieka kaboti ore [grimzdo {len(grimzta)}, liko {liko}]")
# 15.34: artima snaigė priešais eglę, už kurios – langas: ant jo nenutupia nei ties viršūne, nei ties šakomis, o praskridusi
# lango viršų ir vėjo nupūsta už eglės krašto neužsikabina atgal
langai.clear()
a.taikyti_nustatymus(dict(nn, egles=True, dydis=200, vejas_ijungtas=False, svyravimas=0, sniego_senis=False))
e = max(a.egles, key=lambda e: e["ribos"][3] - e["ribos"][1])
el, et, er, eb = (int(v) for v in e["ribos"])
nutupo, bandyta, nupusta, uzkibo = [], 0, 0, []
for dalis in (0.04, 0.3, 0.6, 0.8):  # lango viršus: ties viršūne, šakomis, apačia
    langai[:] = [(1, (max(0, el - 400), int(et + (eb - et) * dalis), er + 400, a.vh - 60), False)]
    a.langai_judejo = True
    eiti(5)
    lapas = a.langai[1]
    eile = [x for x in range(el - 4, er + 5, 7) if sn.egle_dengia(e, x, lapas["t"] - 2)]
    for x in eile[:: max(1, len(eile) // 5)]:
        for nupusti in (False, True):
            f = next(f for f in a.snaiges if f[sn.SGYLIS] >= sn.GILUMO_RIBA and f[sn.SDYDIS] >= 15 and not f[sn.SGRIMZTA])
            f[sn.SY], f[sn.SRIBA], f[sn.SRIBOS] = lapas["t"] - max(lapas["h"]) - 5, None, None
            bandyta += 1
            for _ in range(60):
                f[sn.SX], f[sn.SVX], f[sn.SAMP] = x, 0.0, 0.0
                eiti(1)
                if f[sn.SGRIMZTA]:
                    break
                if nupusti and f[sn.SY] > lapas["t"] + 2:
                    x = er + f[sn.SDYDIS] + 4  # vėjas nupūtė per kadrą už eglės – langas ten atviras, bet jau praskristas
                    nupusta += 1
                    nupusti = False
                    for _ in range(10):
                        f[sn.SX] = x
                        eiti(1)
                        if f[sn.SGRIMZTA] and f[sn.SANT][0]:
                            uzkibo.append((dalis, round(f[sn.SX]), round(f[sn.SY]), lapas["t"]))
                            break
                    break
            if f[sn.SGRIMZTA] and f[sn.SANT][0] and x < er + f[sn.SDYDIS] + 4:
                nutupo.append((dalis, x, round(f[sn.SY])))
            f[sn.SGRIMZTA], f[sn.SRIBOS], f[sn.SRIBA], f[sn.SY] = 0.0, None, None, -60.0
print("  OK " if bandyta >= 20 and not nutupo else "  KLAIDA", f"snaigės (priešais eglę) nenutupia ant lango už jos [bandyta {bandyta}] {nutupo[:4]}")
print("  OK " if nupusta >= 10 and not uzkibo else "  KLAIDA", f"snaigės (nupūstos nuo eglės) neužsikabina ant praskristo lango [{nupusta}] {uzkibo[:4]}")
print("BAIGTA")
