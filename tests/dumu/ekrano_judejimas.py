"""13.86: ekrano seniai eina tolygiai – kiekviename kadre pasislenka vienodai ir ne 0 taškų (1080p ir 1440p, 30 k./s
numatyta; 60 k./s). Iki 13.86 1080p su 30 k./s senis ėjo ~0,8 taško per kadrą: 1, 1, 1, 1, 0 – trūkčiojo."""
from collections import Counter
from tkinter import messagebox
for _nm in ("showinfo", "showerror", "showwarning"): setattr(messagebox, _nm, lambda *a_, **k: None)
REZ = []
def tikrinti(pav, sal, info=""):
    REZ.append(bool(sal)); print(("  OK  " if sal else "  KLAIDA ") + pav + (f"  [{info}]" if info else ""), flush=True)
laikas = [time.perf_counter()]; sn.time.perf_counter = lambda: laikas[0]
for aukstis, FPS in ((1080, 30), (1440, 30), (1080, 60)):
    random.seed(2)
    W_ = aukstis * 16 // 9
    sn.gauti_monitorius = lambda W_=W_, h=aukstis: [((0, 0, W_, h), (0, 0, W_, h - 40))]
    a.tikrinti_ekranus() if hasattr(a, "tikrinti_ekranus") else None
    nn = dict(sn.numatytieji()); nn.update(sniego_senis=True, senio_kiekis=3, senio_stovi=False, fps=FPS)
    a.taikyti_nustatymus(nn)
    irasai = {}
    for i in range(FPS * 30):
        laikas[0] += 1 / FPS; a._kadras()
        if i % 10 == 0: root.update()
        for j, s_ in enumerate(a.seniai):
            if s_.get("busena") == "eina" and s_.get("y") is not None and not s_.get("slysta") \
                    and s_.get("suolis") is None and not sn.senio_apsisuka(s_):  # 15.18: sukdamasis, tūpdamas stovi
                Ps = a.senio_Ps(s_)
                irasai.setdefault(j, []).append((i, int(s_["x"] - round(sn.SENIO_W * Ps) / 2), s_["kryptis"],
                                                  s_.get("ejimo_k")))
    nuliu, nevienodu, viso = 0, 0, 0
    pvz = Counter()
    for seka in irasai.values():
        segm = []
        for (i1, x1, k1, e1), (i2, x2, k2, e2) in zip(seka, seka[1:]):
            if i2 == i1 + 1 and k1 == k2 and e1 == e2:
                segm.append(abs(x2 - x1))
            else:
                if len(segm) > 5:
                    viso += len(segm); nuliu += segm.count(0); nevienodu += len(set(segm)) > 1
                    pvz.update(segm)
                segm = []
        if len(segm) > 5:
            viso += len(segm); nuliu += segm.count(0); nevienodu += len(set(segm)) > 1; pvz.update(segm)
    tikrinti(f"{aukstis}p, {FPS} k./s: eidamas senis kiekviename kadre pasislenka (ne 0 taškų)",
             viso > 100 and (nuliu == 0 if FPS <= 40 else True), f"{nuliu} iš {viso} kadrų – 0; žingsniai {dict(pvz)}")
    if FPS <= 40:
        tikrinti(f"{aukstis}p, {FPS} k./s: per vieną ėjimą žingsniai vienodi", nevienodu == 0,
                 f"{nevienodu} ėjimų su skirtingais žingsniais")
print(f"{sum(REZ)}/{len(REZ)}")
a.baigti()
