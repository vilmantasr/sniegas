laikas = [time.perf_counter()]
sn.time.perf_counter = lambda: laikas[0]
a.kadras = lambda: None
def eiti(sek):
    for i in range(int(sek * 30)):
        laikas[0] += 1 / 30; a._kadras()
        if i % 30 == 0: root.update()
random.seed(3)
nn = dict(sn.numatytieji()); nn.update(sniego_senis=False, valytuvai=False, bumbulai=False, egles=False, girliandos=False, fejerverkai=False, kiekis=200)
a.taikyti_nustatymus(nn); eiti(20)
m = 1500 / max(1, sum(a.n["tipai"])); a.n["tipai"] = [int(x * m) for x in a.n["tipai"]]; a.pritaikyti_kieki(visame_ekrane=False); print("snaigių", len(a.snaiges))
H = a.min_pagrindas
for t in range(12):
    eiti(5)
    ys = [f[sn.SY] for f in a.snaiges if 0 <= f[sn.SY] < H]
    juostos = [sum(1 for y in ys if i * H / 6 <= y < (i + 1) * H / 6) for i in range(6)]
    print(f"t={5*(t+1):3d}s ekrane={len(ys):4d} juostos(viršus→apačia)={juostos}", flush=True)
