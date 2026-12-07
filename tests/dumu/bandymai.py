# Brangus dalinis kopijavimas: kiek kartų per 60 s vis tiek išbandomas (kiekvienas – trūktelėjimas)
laikas = [time.perf_counter()]
sn.time.perf_counter = lambda: laikas[0]
a.kadras = lambda: None
random.seed(3)
nn = dict(sn.numatytieji()); nn.update(fps=60); a.taikyti_nustatymus(nn)
o_bb = sn.gdi32.BitBlt
def bb(dc, x, y, w, h, *r):
    laikas[0] += (0.6e-3 if w * h > 1e6 else 60e-6) if dc != a.fdc else (0.8e-3 if w * h > 1e6 else 4e-6)
    return o_bb(dc, x, y, w, h, *r)
sn.gdi32.BitBlt = bb
for i in range(60):
    laikas[0] += 1/60; a._kadras()
dal = 0; dal_atst = 0; n = 0
for i in range(60 * 60):
    laikas[0] += 1/60; a._kadras()
    if a._ekrano_kv > 1: dal += 1
    n += 1
print("daliniai kadrai į ekraną per 60 s:", dal, "| įvertis µs", round(a.kaina_staciakampio * 1000, 1), "| tarpas", a.__dict__.get("bandymo_tarpas"))
