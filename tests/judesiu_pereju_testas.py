"""15.18: judesiai be šuolių per vieną kadrą – žaisliuko startas, eglučių lemputės keičiantis režimui, senio šuolis ir
apsisukimas, valytuvo apsisukimas."""
import random
import types

from _pagalba import Tikrintojas, uzkrauti

sn = uzkrauti()
t = Tikrintojas()
laikas = [100.0]
sn.time.perf_counter = lambda: laikas[0]

b, v, didz = {"gusis": [0.0, sn.ZAISLIUKO_GUSIS, 200.0]}, 0.0, 0.0
while (d := sn.zaisliuko_gusis(b, 1 / 30)) is not None:
    v, didz = v + d, max(didz, d)
t.tikrinti("gūsis suteikia visą greitį", abs(v - 200) < 1e-6, v)
t.tikrinti("gūsis – palaipsniui (per kadrą mažiau nei šeštadalis)", didz < 200 / 6, didz)

rnd = random.Random(5)
lemp = [(r, 0, sn.LEMPUCIU_SPALVU_TVARKA[r % len(sn.LEMPUCIU_SPALVU_TVARKA)], r) for r in range(20)]
m = sn.naujas_mirksejimas(rnd, lemp)
sokis, pilnos, tuscios = 0, False, False
for rez in sn.MIRKSEJIMO_REZIMAI * 3:
    m.update(rezimas=rez, liko=99.0, t=0.0)
    for _ in range(300):
        seni = m["lygiai"]
        sn.mirksejimo_zingsnis([{"mirk": m}], 1 / 30)
        sokis = max(sokis, *(abs(x - y) for x, y in zip(m["lygiai"], seni)))
        if rez == "pildosi":
            pilnos, tuscios = pilnos or min(m["lygiai"]) == sn.LEMPUCIU_PILNA, tuscios or not any(m["lygiai"])
t.tikrinti("eglučių lemputės ryškumas per kartą – ne daugiau kaip 2 lygiais", sokis <= 2, sokis)
t.tikrinti("„pildosi“ – ir visos šviečia, ir visos užgęsta", pilnos and tuscios, (pilnos, tuscios))
g = {"mirk": sn.girliandos_valdiklis(rnd, 20)}
g["mirk"].update(rezimas="pildosi", t=0.0, liko=99.0)
sumos = []
for _ in range(400):
    sn.girliandu_zingsnis([g], 1 / 30, 1.0)
    sumos.append(sum(g["mirk"]["sviesa"]))
t.tikrinti("girlianda „pildosi“ – prisipildo ir užgęsta", max(sumos) > 19.9 and min(sumos[60:]) < 0.5, (max(sumos), min(sumos)))

a = sn.Sniegas.__new__(sn.Sniegas)
a.n, a.k = {"senio_stovi": False}, 1.0
a.ivykis = lambda *_: None
n = len(sn.SENIO_KADRAI)
s = {"busena": "eina", "kryptis": 1, "faze": 0.0, "t": 0.0, "st": {"t": 100}}
a.senio_kadras(s)
s["kryptis"] = -1
nr = a.senio_kadras(s)
t.tikrinti("apsisukdamas senis pirma atsuka tik galvą", nr < n and sn.SENIO_KADRAI[nr] == ("dairosi_be", 0), nr)
laikas[0] += sn.SENIO_APSISUKA + 0.01
nr = a.senio_kadras(s)
t.tikrinti("… tada eina į kitą pusę", nr >= n and sn.SENIO_KADRAI[nr - n][0] == "eina", nr)
s.update(suolis=(0.0, 150.0))
pozos = []
while s["busena"] == "eina":
    pozos.append(sn.SENIO_KADRAI[a.senio_kadras(s) % n])
    a.senis_atsispiria(s, 1 / 30)
t.tikrinti("prieš šuolį pritūpia", set(pozos) == {("pritupia", 0), ("pritupia", 1)} and 5 <= len(pozos) <= 9, pozos)
t.tikrinti("… ir atsispiria", s["vx"] == 150.0 and s["vy"] < 0 and s["suolis"] is None)

e = {"kryptis": 1, "busena": "vaziuoja", "pakeltas": 0}
sn.valyt_vaizdas(e)
e["kryptis"], eiga = -1, []
for _ in range(14):
    eiga.append(sn.valyt_vaizdas(e))
    laikas[0] += 1 / 30
t.tikrinti("valytuvas pakelia verstuvą, apsisuka, nuleidžia", eiga[0] == (False, 1) and (False, 2) in eiga and (True, 2) in eiga
           and eiga[-1] == (True, 0), eiga)

b = {"anim": None, "gusis": [0.1, 0.35, 200.0], "R": 20, "busena": "rieda"}
z = types.SimpleNamespace(pasirinkti=lambda *_: [0], be_ismingimo=lambda b, anim, kita: "susitraukia",
                          zaisliuko_vaizdas=lambda b: (0, 0), sudauzyti=lambda b: None)
sn.Sniegas.pradeti_dingima(z, b)
t.tikrinti("dingstančio žaisliuko gūsis nutraukiamas", b["busena"] == "nyksta" and b["gusis"] is None, b)
t.baigti()
