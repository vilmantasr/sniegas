# Būsenų invariantų sekiklis: apgaubia a._kadras, praneša apie ilgiau nei riba trunkančius nelogiškus derinius
import collections as _col
SIM = _col.Counter()
for _nm, _sk in (("seniu_zingsnis", "s"), ("valytuvu_zingsnis", "v"), ("zaisliuku_zingsnis", "b"), ("ziburelu_zingsnis", "z")):
    def _apg(dt, _f=getattr(a, _nm), _sk=_sk):
        SIM[_sk] += dt
        return _f(dt)
    setattr(a, _nm, _apg)
_PR = {}; INV = _col.Counter(); INV_PAV = {}
def _pazeidimas(raktas, objektas, salyga, riba, aprasas, sk="s"):
    kl = (raktas, id(objektas))
    if not salyga:
        _PR.pop(kl, None); return
    t0 = _PR.setdefault(kl, SIM[sk])
    if SIM[sk] - t0 > riba and kl not in INV_PAV:
        INV_PAV[kl] = aprasas() if callable(aprasas) else aprasas
        INV[raktas] += 1
def _snaigiu_laikas(dt, *x_, _f=a.zingsnis, **k_):
    SIM["f"] += dt
    return _f(dt, *x_, **k_)
a.zingsnis = _snaigiu_laikas
_k0 = a._kadras
def _kadras_su_tikrinimu():
    _k0()
    n = a.n
    for s_ in getattr(a, "seniai", ()):
        b = s_.get("busena")
        _pazeidimas("senis: tikslas_x vaikštant", s_, s_.get("tikslas_x") is not None and not n["senio_stovi"] and b == "eina", 1.0,
                    lambda: f"x={s_['x']:.0f} t={s_['tikslas_x']}")
        _pazeidimas("senis: spiria užsilikęs", s_, s_.get("spiria", 0) > 0, 1.0, lambda: f"{b} spiria={s_.get('spiria'):.2f} zaisliukai={len(getattr(a, 'zaisliukai', ()))}")
        _pazeidimas("senis: miega ne stovint", s_, s_.get("miega") and b != "stovi", 0.2, lambda: b)
        _pazeidimas("senis: griuva ne einant", s_, s_.get("griuva") is not None and b != "eina", 0.2, lambda: b)
        trumpi = {"mojuoja": 1.3, "rankos": 1.2, "dreba": sn.SENIO_DREBA_TRUKME, "dairosi": s_.get("dairytis") or 2.0,
                  "nukrenta": 0.3, "ciaudi": sn.SENIO_CIAUDI_TRUKME[1]}
        _pazeidimas("senis: įstrigo trumpame veiksme", s_, b in trumpi and s_.get("t", 0) > trumpi[b] + 1.5, 0.0,
                    lambda: f"{b} t={s_['t']:.1f}")
        _pazeidimas("senis: stovi per ilgai (ne miega)", s_, b == "stovi" and not s_.get("miega") and s_.get("t", 0) > 20, 0.0,
                    lambda: f"t={s_['t']:.1f} stoveti={s_.get('stoveti')}")
        _pazeidimas("senis: už ekrano ant paviršiaus", s_, b in sn.SENIO_ANT_PAVIRSIAUS + ("nukrenta",) and not s_.get("iseina")
                    and s_.get("x") is not None and not -5 <= s_["x"] <= a.vw + 5, 0.0,
                    lambda: f"{b} x={s_['x']:.0f} vw={a.vw} pav={s_.get('pav')} ruožai={a.zemes_ruozai} veiksmai={ZURN[-4:]}")
        _pazeidimas("senis: pav None ant paviršiaus", s_, b in sn.SENIO_ANT_PAVIRSIAUS and not s_.get("pav"), 0.1, lambda: b)
    for e in getattr(a, "valytuvai", ()):
        b = e.get("busena")
        _pazeidimas("valytuvas: verstuvas ne važiuojant", e, e.get("verstuvas", 0) > 0 and b != "vaziuoja", 0.1, lambda: b, "v")
        _pazeidimas("valytuvas: verstuvas pakeltas >15 s", e, e.get("verstuvas", 0) > 0, 15.0, lambda: f"x={e['x']:.0f}", "v")
        _pazeidimas("valytuvas: sveikinasi ne važiuojant", e, e.get("sveikinasi") is not None and b != "vaziuoja", 0.1, lambda: b, "v")
        _pazeidimas("valytuvas: sveikinasi >6 s", e, e.get("sveikinasi") is not None, 6.0, "", "v")
        _pazeidimas("valytuvas: stovi vietoje >20 s", e, b == "vaziuoja" and e.get("pauze", 0) > 0, 20.0, "", "v")
    for bb in getattr(a, "zaisliukai", ()):
        _pazeidimas("zaisliukas: NaN", bb, bb.get("x") is not None and (bb["x"] != bb["x"] or (bb.get("y") is not None and bb["y"] != bb["y"])), 0.0, "")
        _pazeidimas("zaisliukas: nyksta/atsiranda >10 s", bb, bb.get("busena") in ("nyksta", "atsiranda"), 10.0, lambda: bb.get("busena"), "b")
        _pazeidimas("zaisliukas: rieda be pav >8 s", bb, bb.get("busena") == "rieda" and not bb.get("pav") and not bb.get("ore"), 8.0, "", "b")
    for f in a.snaiges:  # 15.34: snaigių kirpimas ir grimzdimas (kaip dumu/nukirpimai.py)
        g_, rib = f[sn.SGRIMZTA], f[sn.SRIBOS]
        kur_ = lambda f=f: f"x={f[sn.SX]:.0f} y={f[sn.SY]:.0f} riba={f[sn.SRIBA]} veiksmai={ZURN[-2:]}"
        _pazeidimas("snaigė: grimzta be ribų", f, g_ and rib is None, 0.0, kur_, "f")
        # (monitorių sandūroje kyšanti pusė krinta iki žemesniojo sniego)
        _pazeidimas("snaigė: grimzta per ilgai", f, g_ and rib and max(rib[1]) - f[sn.SRIBA] < 60 * a.k, 2.5, kur_, "f")
        _pazeidimas("snaigė: ribos per toli", f, rib and not g_ and f[sn.SRIBA] - f[sn.SY] > f[sn.SDYDIS] + 20 * a.k, 0.0, kur_, "f")
    for bl in a.blizgesiai:
        f = bl.get("snaige")
        _pazeidimas("snaigė: žiba po sniegu", bl, f is not None and f[sn.SGRIMZTA], 0.1, "", "f")
    for z in getattr(a, "ziburelai", ()):
        _pazeidimas("žiburėlis: budi >40 s", z, z.get("busena") == "budi", 40.0, lambda: str(z.get("planas", ""))[:80], "z")
        _pazeidimas("žiburėlis: skrenda >60 s", z, z.get("busena") == "skrenda", 60.0, lambda: f"x={z.get('x'):.0f} y={z.get('y'):.0f} planas={str(z.get('planas'))[:120]}", "z")
_POZ = {}; SUOLIAI = _col.Counter(); SUOLIU_PAV = []
_zurn_n = [0]
def _suoliai():
    langai_keitesi = len(ZURN) != _zurn_n[0]
    _zurn_n[0] = len(ZURN)
    k = a.k
    grupes = (("senis", getattr(a, "seniai", ()), ("nera", "kabo", "krenta"), 6 * k),
              ("valytuvas", getattr(a, "valytuvai", ()), ("nera", "krenta"), 8 * k),
              ("zaisliukas", getattr(a, "zaisliukai", ()), ("nera", "nyksta", "atsiranda"), 45 * k),
              ("žiburėlis", getattr(a, "ziburelai", ()), ("nera",), 40 * k))
    for vardas, objs, praleisti, riba in grupes:
        for o in objs:
            x, y, b, pav = o.get("x"), o.get("y"), o.get("busena"), o.get("pav")
            ankst = _POZ.get(id(o))
            _POZ[id(o)] = (x, y, b, pav, o.get("ore"))
            if ankst is None or langai_keitesi or x is None or y is None or ankst[0] is None or ankst[1] is None:
                continue
            if b in praleisti or ankst[2] in praleisti or pav != ankst[3]:
                continue
            if vardas == "zaisliukas" and (o.get("ore") or ankst[4]):
                continue
            if pav and pav[0] == "langas" and (st := a.langai.get(pav[1])) is not None and st.get("_judejo"):
                continue
            dx, dy = abs(x - ankst[0]), abs(y - ankst[1])
            if dx > riba or dy > riba:
                SUOLIAI[vardas] += 1
                if len(SUOLIU_PAV) < 40:
                    papild = ""
                    if vardas == "senis":
                        try:
                            at = a.senio_atrama(o, o["x"]); Ps_ = a.senio_Ps(o)
                            papild = f" x {ankst[0]:.0f}->{x:.0f} atrama={tuple(round(v) for v in at) if at else None} krastai={tuple(round(v) for v in a.senio_krastai(at[1], at[2], Ps_)) if at else None} pus={sn.SENIO_W * Ps_ * 0.32:.0f} vw={a.vw} Ps={Ps_:.2f}"
                        except Exception as e_: papild = repr(e_)
                    SUOLIU_PAV.append(f"{vardas} {b} (buvo {ankst[2]}) pav={pav} dx={dx:.0f} dy={dy:.0f} veiksmai={ZURN[-2:]}{papild}")
def _kadras_su_tikrinimu2():
    _kadras_su_tikrinimu()
    _suoliai()
a._kadras = _kadras_su_tikrinimu2
NUKRITO = []
_iv0 = a.ivykis
def _ivykis(t_, *x_):
    if t_ == "seniai: nukrito nuo žemės" and len(NUKRITO) < 6:
        NUKRITO.append(f"ruožai={a.zemes_ruozai} vw={a.vw} vh={a.vh} vx={a.vx} vy={a.vy} monitoriai={getattr(a, 'monitoriai', None)} "
                       f"seniai={[(round(o['x']), o['busena'], o.get('pav'), o.get('iseina'), o.get('tikslas_x')) for o in a.seniai]} veiksmai={ZURN[-3:]}")
    return _iv0(t_, *x_)
a.ivykis = _ivykis
import atexit
def _ataskaita():
    print("INVARIANTAI:", dict(INV), "SIM", {k: round(v) for k, v in SIM.items()})
    for (r, _), ap in list(INV_PAV.items())[:30]: print("   ", r, "|", ap)
    print("ŠUOLIAI:", dict(SUOLIAI))
    for x_ in NUKRITO: print("   NUKRITO NUO ŽEMĖS:", x_)
    for x_ in SUOLIU_PAV[:25]: print("    ", x_)
atexit.register(_ataskaita)
exec(open(os.path.join(_cia, os.environ.get("BAZINIS", "scenarijus.py")), encoding="utf-8").read())
