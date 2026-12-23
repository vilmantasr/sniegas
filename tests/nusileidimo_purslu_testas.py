"""15.14: nusileidus sniego purslai trykšta iš po daikto į abi šalis, ne per jį patį (valytuvas, senis, žaisliukas)."""
from _pagalba import Tikrintojas, baze, uzkrauti

sn = uzkrauti()
t = Tikrintojas()
N = 200
a = baze(sn)(aukstis=[20.0] * N, pagrindas=[1000] * N, suspausta=[-99.0] * N, suslegta=[0.0] * N, k=1.0, P=3, valyt_Pe=4, valyt_Pi=4,
             zemes_profilis=[1.0] * N, sustumta=bytearray(N), zemes_kauke=bytearray(N), pustomos=[], _po_seniais={},
             valyt_daleles=[])
a.nusileidimo_purslai(300.0, 979.0, 50.0, 40, -110.0, lange=False)
d = a.valyt_daleles
t.tikrinti("purslai – iš abiejų pusių, ne iš vidurio", len(d) == 40 and all(abs(p["x"] - 300) >= 40 for p in d)
           and {p["x"] > 300 for p in d} == {True, False}, len(d))
t.tikrinti("purslai lekia tolyn nuo daikto", all((p["x"] - 300) * p["vx"] > 0 for p in d))
a.zaisliukas_aria({"x": 300.0, "y": 980.0, "r": 12, "v": 20}, 50.0, smugis=True)
p = a.pustomos
t.tikrinti("žaisliuko išmuštas sniegas – į šalis nuo jo", len(p) == 6 and all(
    (q["x"] - 300) * q["vx"] > 0 and abs(q["x"] - 300) >= 7 for q in p), len(p))
t.baigti()
