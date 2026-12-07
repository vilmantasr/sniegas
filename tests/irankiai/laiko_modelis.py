import math, random
P, n, faze = 1/59.95, 2, 0.002
def sim(naujas, velavimai):
    paskutinis = kitas = faze; vb = 0.0; dts = []; praleista = 0
    for v in velavimai:
        pradzia = kitas + v
        efekt = kitas if naujas and -P*0.25 <= pradzia - kitas < P*0.75 else pradzia
        intervalas = efekt - paskutinis; dts.append(max(1, round(intervalas / P))); paskutinis = efekt
        vblank = math.floor((pradzia - 0.0) / P) * P  # paskutinis vblank iki pabudimo
        anks = (efekt if naujas else pradzia) + n*P - P*0.5
        k = math.ceil((anks - vblank - faze) / P); nk = vblank + k*P + faze
        praleista += round((nk - kitas) / P) > n; kitas = nk
    return dts, praleista
random.seed(1)
vel = [random.choice([0.0005]*50 + [-0.0004]*45 + [0.009, 0.0095, 0.0105, 0.011, 0.012]) for _ in range(3000)]
for naujas in (False, True):
    dts, pr = sim(naujas, vel)
    print("13.41" if naujas else "13.40", "dt≠2P kadrų:", sum(d != 2 for d in dts), "iš", len(dts), "| praleisti atnaujinimai:", pr)
