# 15.33: valytuvas (nuleistu ir pakeltu verstuvu) stumia įsmingantį ar išnyrantį žaisliuką prie lango krašto ar
# kito lango uždengtos ribos – jis nelieka kyšoti nukirstas ore
laikas = [time.perf_counter()]
sn.time.perf_counter = lambda: laikas[0]
a.kadras = lambda: None
langai = [(1, (400, 500, 1300, 900), False)]
SPEC["EnumWindows"] = lambda cb, lp: a.langu_sarasas.extend(langai) or 1
nn = dict(sn.numatytieji())
nn.update(sniego_senis=False, egles=False, girliandos=False, zaisliukai=True, zaisliuku_kiekis=1, valytuvai=True,
          valytuvu_kiekis=1, vejas_ijungtas=False, fps=30)
a.taikyti_nustatymus(nn)
a.langai_judejo = True


def eiti(n):
    for _ in range(n):
        laikas[0] += 1 / 30
        a._kadras()


eiti(60)
pav = ("langas", 1)
b, e = a.zaisliukai[0], a.valytuvai[0]
S = sn.STULPELIS
for vieta_, uzdengia in (("lango kraštas", []), ("uždengta riba", [(2, (1000, 300, 1700, 1000), False)])):
    langai[:] = uzdengia + [(1, (400, 500, 1300, 900), False)]  # pirmas – viršutinis
    a.langai_judejo = True
    eiti(5)
    st = a.langai[1]
    c1, c2 = st["matomi"][0]
    stumta = kyso = 0
    pavyzdys = None
    for busena, anim in (("nyksta", "isminga"), ("atsiranda", "isnyra")):
        for d in (1, -1):
            for verstuvas in (0.0, 1.0):  # nuleistas ir pakeltas
                for nuo_krasto in range(int(b["r"]) + 2, 90, 8):
                    st["h"][c1:c2] = [14.0] * (c2 - c1)
                    krastas = st["l"] + (c2 if d > 0 else c1) * S
                    x = krastas - d * nuo_krasto
                    e.update(pav=pav, st=st, busena="vaziuoja", kryptis=d, x=x - d * (a.valyt_pus() + b["r"] + 6), y=st["t"],
                             atgal=0, verstuvas=verstuvas, pauze=0.0, sveikinasi=None)
                    b.update(pav=pav, st=st, x=x, y=st["t"] - 14.0, ore=False, v=0.0, vy=0.0, busena=busena, anim=anim, t=0.0,
                             trukme=sn.zaisliuko_animacijos_trukme(anim, b["R"]), laikas=0.0)
                    for _ in range(40):
                        eiti(1)
                        if b["busena"] != busena or b["pav"] != pav:
                            break
                        stumta += abs(b["x"] - x) > 1
                        if any(a.zaisliuko_atrama(b, b["x"] + q) is None for q in (-b["r"], b["r"])):
                            kyso += 1
                            pavyzdys = pavyzdys or (busena, d, verstuvas, nuo_krasto, round(b["x"]), round(krastas), round(e["x"]))
    print("  OK " if stumta > 20 and not kyso else "  KLAIDA",
          f"nukirpimai (stumiamas žaisliukas, {vieta_}) nekyšo per kraštą [stumta kadrų {stumta}, kyšo {kyso}] {pavyzdys or ''}")
print("BAIGTA")
