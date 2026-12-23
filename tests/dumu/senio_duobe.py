# 15.34: iš aukštai nukritęs senis palieka sniege duobę (žemėje ir ant lango), o tik nuo laiptelio nužengęs – ne
laikas = [time.perf_counter()]
sn.time.perf_counter = lambda: laikas[0]
a.kadras = lambda: None
random.seed(5)
LANGAS = (500, 400, 1300, 800)
SPEC["EnumWindows"] = lambda cb, lp: a.langu_sarasas.extend([(2, (900, 300, 1100, 900), False), (1, LANGAS, False)]) or 1
nn = dict(sn.numatytieji())
nn.update(egles=False, zaisliukai=False, valytuvai=False, girliandos=False, vejas_ijungtas=False, fps=30, max_aukstis=80,
          sniego_senis=True, senio_kiekis=1)
a.taikyti_nustatymus(nn)
a.langai_judejo = True


def eiti(n):
    for _ in range(n):
        laikas[0] += 1 / 30
        a._kadras()


# matuojama tik pats smūgis: tą patį kadrą sniegą keičia ir snygis, vėjas, slūgimas
smugiai = []
_ismusa = getattr(a, "senis_ismusa_duobe", None)


def ismusa(s_, *x):
    h = a.aukstis if s_["st"] is None else s_["st"]["h"]
    pries = list(h)
    _ismusa(s_, *x)
    smugiai.append((pries, list(h)))


a.senis_ismusa_duobe = ismusa


def kristi(x, y, st, vy=0.0, **nust):
    """Senis numetamas ties x iš aukščio y; grąžina (sniegas prieš, po, senis, jo gniūžtės stulpeliai)."""
    a.n.update(dict(kaupti_apacioje=True, kaupti_languose=True), **nust)
    h, x0 = (a.aukstis, 0) if st is None else (st["h"], st["l"])
    h[:] = [20.0] * len(h)
    o.update(busena="krenta", x=x, y=y, vy=vy, vx=0.0, pav=None, st=None, y_fiks=None, iskris=None, letai=None, t=0.0)
    smugiai.clear()
    for _ in range(150):
        eiti(1)
        if o["busena"] == "nukrenta":
            break
    s_a, s_b = a.senio_gniuztes_stulpeliai(o, a.senio_Ps(o), x0)
    pries, po = smugiai[0] if smugiai else (list(h), list(h))
    return pries, po, o, (s_a, s_b)


eiti(60)
o = a.seniai[0]
lapas = a.langai[1]
for pav, st, x, y in (("žemėje", None, 1500, 500), ("ant lango", lapas, 700, 60)):
    pries, po, s, (c1, c2) = kristi(x, y, st)
    vid = (c1 + c2) // 2
    gylis, krastas = pries[vid] - po[vid], max(po[c1 - 12:c1] + po[c2:c2 + 12]) - 20
    netektis = sum(pries) - sum(po)
    remiasi = s["y"] - ((a.pagrindas[vid] if st is None else st["t"]) - po[vid])
    ger = s["busena"] == "nukrenta" and gylis > 3 * a.k and krastas > 0.5 and netektis > 0 and abs(remiasi) < 3 * a.k
    print("  OK " if ger else "  KLAIDA", f"duobė ({pav}): gylis {gylis:.1f}, kraštai +{krastas:.1f}, "
          f"senis nuo dugno {remiasi:.1f}, minus {netektis:.0f}")
    liko = po[vid]
    s.update(busena="eina", kryptis=-1, t=0.0, tikslas_x=None, iki_pauzes=99.0)
    eiti(90)
    h = a.aukstis if st is None else st["h"]
    print("  OK " if h[vid] < 20 - 2 * a.k else "  KLAIDA", f"duobė ({pav}) lieka seniui nuėjus [{liko:.1f} → {h[vid]:.1f}]")
pries, po, s, (c1, c2) = kristi(1500, a.pagrindas[500] - 24, None)
print("  OK " if s["busena"] == "nukrenta" and not smugiai else "  KLAIDA", "duobė: vos nužengus neišmušama")
# prie uždengto lango krašto – sniegas po kitu langu neliečiamas; nekaupiant – duobės nėra
pries, po, s, (c1, c2) = kristi(870, 60, lapas)
uz = (900 - LANGAS[0]) // sn.STULPELIS + 1
print("  OK " if s["busena"] == "nukrenta" and po != pries and po[uz:uz + 40] == pries[uz:uz + 40] else "  KLAIDA",
      "duobė: po kitu langu sniegas nepaliestas")
pries, po, s, _ = kristi(1500, 500, None, kaupti_apacioje=False)
print("  OK " if s["busena"] == "nukrenta" and po == pries else "  KLAIDA", "duobė: nekaupiant sniego nusileidžia be klaidų")
print("BAIGTA")
