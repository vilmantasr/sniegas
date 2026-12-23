# SCENARIJUS=tests/dumu/dengimas.py: Kas paskutinis piešė kadro buferio taškus: ar žemės žaisliukas kur nors matosi PO kelio sniego viršumi.
laikas = [time.perf_counter()]
sn.time.perf_counter = lambda: laikas[0]
a.kadras = lambda: None
random.seed(int(os.environ.get("SEKLA", "4")))
nn = dict(sn.numatytieji()); nn.update(snaiges=False, sniego_senis=False, egles=True, egliu_kiekis=14,
          zaisliukai=True, zaisliuku_kiekis=14, valytuvai=True, valytuvu_kiekis=3, girliandos=False, zaisliukai_languose=False)
a.taikyti_nustatymus(nn)
for c in range(len(a.aukstis)):
    if a.pagrindas[c] is not None: a.aukstis[c] = 30.0; a.kelias[c] = 14.0
a.pilnas_perpiesimas = True
W, H = a.vw, a.vh
lab = bytearray(W * H)
clip = [None]; stekas = []
def zym(x, y, w, h, v, kur=None, kl=None):
    l, t, r, b = x, y, x + w, y + h
    c_ = clip[0] if kur is None else kl
    if c_:
        cl, ct, cr, cb = c_; l, t, r, b = max(l, cl), max(t, ct), min(r, cr), min(b, cb)
    l, t, r, b = max(0, l), max(0, t), min(W, r), min(H, b)
    if r <= l: return
    kur = lab if kur is None else kur
    row = bytes([v]) * (r - l)
    for yy in range(t, b): kur[yy * W + l: yy * W + r] = row
# 15.03: kelias priešais daiktus kopijuojamas vienu TransparentBlt iš kelio buferio (a._kelio_buf, piešiama ekrano
# koordinatėmis) – sekama, kurie buferio taškai yra kelias (PatBlt), kad kopija pažymėtų tik juos
kbl = bytearray(W * H); kclip = [None]; kstekas = []
def kbdc():
    kb = a.__dict__.get("_kelio_buf")
    return kb[1]["dc"] if kb else None
SP = sn_SPEC = SPEC
o = {k: SP.get(k) for k in ("BitBlt", "TransparentBlt", "PatBlt", "FillRect", "SaveDC", "RestoreDC", "IntersectClipRect")}
def call(k, *x):
    f = o[k]; return f(*x) if callable(f) else 1
zaislsp = set()
scr = bytearray(W * H)
def bb(d, x, y, w, h, s_, *r):
    if d == a.fdc: zym(x, y, w, h, 1 if s_ == a.sdc else 6)
    elif s_ == a.fdc:
        l, t, rr, b = max(0, x), max(0, y), min(W, x + w), min(H, y + h)
        for yy in range(t, b): scr[yy * W + l: yy * W + rr] = lab[yy * W + l: yy * W + rr]
    return call("BitBlt", d, x, y, w, h, s_, *r)
def tb(d, x, y, w, h, s_, *r):
    if d == a.fdc:
        if s_ in zaislsp: zym(x, y, w, h, 2)
        elif s_ is not None and s_ == kbdc():
            l, t, rr, b = max(0, x), max(0, y), min(W, x + w), min(H, y + h)
            if clip[0]:
                cl, ct, cr, cb = clip[0]; l, t, rr, b = max(l, cl), max(t, ct), min(rr, cr), min(b, cb)
            for yy in range(t, b):
                for xx in range(l, rr):
                    if kbl[yy * W + xx]: lab[yy * W + xx] = 4   # kiti permatomi (eglės, sprite) – žymės nekeičia (atsargiai)
    return call("TransparentBlt", d, x, y, w, h, s_, *r)
def pb(d, x, y, w, h, *r):
    if d == a.fdc: zym(x, y, w, h, 4)
    elif d is not None and d == kbdc(): zym(x, y, w, h, 1, kbl, kclip[0])
    return call("PatBlt", d, x, y, w, h, *r)
def fr(d, r_, *z):
    if d == a.fdc:
        rr = getattr(r_, "_obj", r_); zym(rr.left, rr.top, rr.right - rr.left, rr.bottom - rr.top, 5)
    elif d is not None and d == kbdc():
        rr = getattr(r_, "_obj", r_); zym(rr.left, rr.top, rr.right - rr.left, rr.bottom - rr.top, 0, kbl, kclip[0])
    return call("FillRect", d, r_, *z)
def sv(d):
    if d == a.fdc: stekas.append(clip[0])
    elif d is not None and d == kbdc(): kstekas.append(kclip[0])
    return call("SaveDC", d)
def rs(d, n):
    if d == a.fdc: clip[0] = stekas.pop() if stekas else None
    elif d is not None and d == kbdc(): kclip[0] = kstekas.pop() if kstekas else None
    return call("RestoreDC", d, n)
def ic(d, l, t, r, b):
    if d == a.fdc:
        c = clip[0]; clip[0] = (l, t, r, b) if c is None else (max(l, c[0]), max(t, c[1]), min(r, c[2]), min(b, c[3]))
    elif d is not None and d == kbdc():
        c = kclip[0]; kclip[0] = (l, t, r, b) if c is None else (max(l, c[0]), max(t, c[1]), min(r, c[2]), min(b, c[3]))
    return call("IntersectClipRect", d, l, t, r, b)
SP.update(BitBlt=bb, TransparentBlt=tb, PatBlt=pb, FillRect=fr, SaveDC=sv, RestoreDC=rs, IntersectClipRect=ic)
eglsp = set()
S = sn.STULPELIS
stat = [0, 0, 0]; blogi2 = [0]; pvz2 = []; blogi = 0; pvz = []; tikrinta = 0; arti_egles = 0
kadru = 30 * int(os.environ.get("SEK", "120"))
for i in range(kadru):
    laikas[0] += 1/30
    zaislsp = {bu["sprite"]["dc"] for bu in a.zaisliukai if bu.get("sprite")}
    eglsp = {v[2]["dc"] for v in a.__dict__.get("_egliu_paveiksleliai", {}).values() if v[2]}
    a._kadras()
    if i % 30 == 0: root.update()
    kel = a.kelias
    # 14.12: stumiamos krūvos stulpeliai piešiami kas 1 px (tarp stulpelių vidurių – tiesiškai) – jų viršus kitoks
    kr_, po_v = a.kruvu_stulpeliai(0, len(kel)) if hasattr(a, "kruvu_stulpeliai") else (set(), set())
    # 14.33: valytuvo piešinys (permatomas_kopijavimas) čia nežymimas – jo vietoje (krūva iki pat verstuvo sienelės,
    # 14.23+) liktų po juo nupiešto žaisliuko žymė, nors ekrane jį dengia valytuvas
    _Pe = getattr(a, "valyt_Pe", 0) or 0
    _W, _H = round(sn.VALYT_PLOTIS * _Pe), round(sn.VALYT_AUKSTIS * _Pe)
    valyt_rib = [(int(v["x"] - _W / 2), int(v["y"]) - _H + 1, v["kryptis"] < 0)
                 for v in a.valytuvai if v["busena"] != "nera" and v.get("y") is not None and _Pe]
    def po_valytuvu(x, y):  # tik nepermatomi valytuvo langeliai (pro permatomus žaisliukas ir turi matytis)
        for l_, t_, kaire in valyt_rib:
            if l_ <= x < l_ + _W and t_ <= y < t_ + _H:
                cx, ry = min(13, int((x - l_) / _Pe)), min(9, int((y - t_) / _Pe))
                if kaire: cx = 13 - cx
                eil = sn.VALYT_RASTAS[ry] or sn.VALYT_RATAI[0]
                if eil[cx] != ".": return True
        return False

    zemes_v = [e for e in a.valytuvai if e.get("pav") is not None and e["pav"][0] == "zeme"
               and e["busena"] == "vaziuoja" and e.get("verstuvas", 0.0) <= 0 and e.get("atgal", 0) <= 0
               and e.get("kruvos_ilgis", 0) > 0 and e.get("pauze", 0.0) <= 0] if kr_ else []

    def kel_top(c, x):
        v = kel[c]
        if c not in kr_:
            return int(a.pagrindas[c] - v)
        def kk(j):
            j = min(len(kel) - 1, max(0, j))
            return v if j in po_v and kel[j] < 1.0 else kel[j]
        # 14.90+: kontūras – ta pačia funkcija kaip piesti_kelia (tiesinė formulė ties krūvos lūžiais skyrėsi 1–2 px)
        vv = sn.kruvos_px_aukstis(zemes_v, kel, c, S, v, kk(c - 1), kk(c + 1))[x - c * S]
        return int(a.pagrindas[c] - vv) if vv >= 1.0 else int(a.pagrindas[c])
    stat[0] += len([v for v in a.valytuvai if not sn.ant_lango(v)])
    for bu in a.zaisliukai:
        if bu.get("sena") and not sn.ant_lango(bu) and any(bu["sena"][0] < e["ribos"][2] and bu["sena"][2] > e["ribos"][0] for e in a.egles): stat[1] += 1
    kv_ = [kel[c] for c in range(len(kel))]; stat[2] = max(stat[2], max(kv_))
    pg = [p_ for p_ in a.pagrindas if p_ is not None]
    if pg:
        yb = int(max(pg)); ya = int(min(pg) - max(kel) - 1)
        for y in range(max(0, ya), min(H, yb)):
            x = scr.find(2, y * W, y * W + W)
            while x >= 0:
                xx = x - y * W; c = xx // S
                if c < len(kel) and a.pagrindas[c] is not None and kel[c] >= 1 and kel_top(c, xx) <= y < a.pagrindas[c] \
                        and not po_valytuvu(xx, y):
                    blogi2[0] += 1
                    if len(pvz2) < 5: pvz2.append((i, xx, y))
                x = scr.find(2, x + 1, y * W + W)
    for bu in a.zaisliukai:
        s_ = bu.get("sena")
        if not s_ or sn.ant_lango(bu): continue
        l, t, r, b = s_
        for x in range(max(0, l), min(W, r)):
            c = x // S
            if c >= len(kel) or a.pagrindas[c] is None or kel[c] < 1: continue
            y0 = kel_top(c, x)
            for y in range(max(t, y0), min(b, int(a.pagrindas[c]))):
                if po_valytuvu(x, y): continue
                tikrinta += 1
                if lab[y * W + x] == 2:
                    blogi += 1
                    if len(pvz) < 5: pvz.append((i, x, y, y0, round(kel[c], 1), bu["busena"]))
print("tikrinta taškų", tikrinta); print("žaisliuko taškų po kelio sniegu:", blogi, pvz)
print("visame kelyje:", blogi2[0], pvz2)
print("valytuvų-kadrų", stat[0], "žaisliukų už eglės kadrų", stat[1], "kelio maks", round(stat[2],1))
