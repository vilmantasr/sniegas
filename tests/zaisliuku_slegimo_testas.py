"""15.10: riedantis žaisliukas tą patį sniegą suslegia tik kartą (anksčiau spausdamas vis iš naujo sunaikindavo pusnis),
o nusileidęs po šuolio sniego nesunaikina – tik išmeta."""
from _pagalba import Tikrintojas, baze, uzkrauti

sn = uzkrauti()
t = Tikrintojas()
N = 200


def programa(aukstis):
    return baze(sn)(aukstis=[aukstis] * N, pagrindas=[1000] * N, suspausta=[-99.0] * N, suslegta=[0.0] * N, k=1.0,
                    zemes_profilis=[1.0] * N, sustumta=bytearray(N), zemes_kauke=bytearray(N), pustomos=[], _po_seniais={})


def rieda(a, kartu, nuo=0.0):
    for i in range(kartu):
        b = {"x": 0.0, "r": 12, "v": 20}
        while b["x"] < N * sn.STULPELIS:
            a.zaisliukas_aria(b, nuo + i * 10.0)
            b["x"] += sn.STULPELIS


a = programa(20.0)
rieda(a, 1)
po1 = sum(a.aukstis) / N
rieda(a, 40, 100.0)
po41 = sum(a.aukstis) / N
t.tikrinti("pirmą kartą sniegas susislegia", po1 < 19.5, f"{po1:.1f}")
t.tikrinti("40 kartų pervažiavus lieka bent suslėgtas sniegas", po41 >= 20 * sn.KRUVOS_SUSLEGIMAS - 0.5, f"{po41:.1f}")
a.aukstis = [h + 10 for h in a.aukstis]
rieda(a, 1, 900.0)
t.tikrinti("naujas sniegas vėl slegiamas", sum(a.aukstis) / N < po41 + 9.8, f"{sum(a.aukstis) / N:.1f}")
a.aukstis = [0.0] * N  # nuvalyta – suslėgimo riba neturi likti sena
rieda(a, 1, 1000.0)
a.aukstis = [8.0] * N
rieda(a, 1, 1100.0)
rieda(a, 1, 1200.0)
t.tikrinti("nuvalius ir prisnigus iš naujo – slegiamas", sum(a.aukstis) / N < 7.9, f"{sum(a.aukstis) / N:.2f}")
a = programa(20.0)
pries = sum(a.aukstis)
a.zaisliukas_aria({"x": 300.0, "y": 980.0, "r": 12, "v": 20}, 50.0, smugis=True)
isviso = sum(a.aukstis) + sum(p["kiekis"] for p in a.pustomos)
t.tikrinti("smūgis sniego nesunaikina", a.pustomos and abs(isviso - pries) < 1e-6, f"{pries:.1f} → {isviso:.1f}")
t.tikrinti("po duobute likęs sniegas – dar purus", max(a.suslegta) == 0, max(a.suslegta))
t.baigti()
