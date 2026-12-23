"""15.16: snaigių piešiniai – šešiakampiai (adatėlės ir stulpelis – 2 kartų simetrijos), aštuonšakių nėra."""
import math

from _pagalba import Tikrintojas, uzkrauti

sn = uzkrauti()
t = Tikrintojas()
blogi = []
for pav, rusis, forma in sn.TIPAI:
    if rusis == "taskas" or forma[2] == "gniuzuliukas":
        continue
    p = sn.formos_taskai(rusis, forma, 100)
    g = {(round(x), round(y)) for x, y in zip(p[::2], p[1::2])}
    s = 2 * math.pi / forma[1]
    pasukta = [(x * math.cos(s) - y * math.sin(s), x * math.sin(s) + y * math.cos(s)) for x, y in zip(p[::2], p[1::2])]
    if forma[1] not in (2, 6) or any(min(math.dist(q, z) for z in g) > 2 for q in pasukta):
        blogi.append(pav)
t.tikrinti("snaigės – tik 6 (ar 2) kartų simetrijos, kokia nurodyta", not blogi, blogi)
t.baigti()
