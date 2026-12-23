"""15.13: žaisliukas dingsta tik (beveik) sustojęs ir tokiu posūkiu, kokiu gulėjo (anksčiau susitraukdamas ar
ištirpdamas staiga pasisukdavo kepurėle į viršų), o atsiradęs kepurėle į viršų taip ir pradeda riedėti."""
import math

from _pagalba import Tikrintojas, uzkrauti

sn = uzkrauti()
t = Tikrintojas()
K, B = sn.ZAISLIUKU_KADRAI, sn.ZAISLIUKU_BLYKSNIAI


def kepure(g):
    """Kampas nuo piešinio vidurio iki toliausiai esančio langelio (kepurėlės kilputės)."""
    c = (len(g) - 1) / 2
    x, y = max(((x, y) for y, e in enumerate(g) for x, s in enumerate(e) if s), key=lambda p: math.dist(p, (c, c)))
    return math.atan2(y - c, x - c)


blogi = []
for R in (7, 12, 20):
    for sukt in range(K):
        a = kepure(sn.zaisliuko_kadras(R, 0, "juosta", sukt, 0, 0))
        b = kepure(sn.zaisliuko_kadras(R, 0, "juosta", K, 0, sukt))  # pirmas mažėjantis
        if abs(math.remainder(a - b, 2 * math.pi)) > 0.35:
            blogi.append((R, sukt))
        rutulys = sn.zaisliuko_kadras(R, 0, "juosta", sukt, 0, 0)
        tirpsta = sn.zaisliuko_kadras(R, 0, "juosta", K + R - 1 + B, 0, sukt)
        if any(s is not None and s != rutulys[y][x] for y, e in enumerate(tirpsta) for x, s in enumerate(e)):
            blogi.append((R, sukt, "tirpsta"))
t.tikrinti("dingimo kadrai – to paties posūkio kaip gulintis žaisliukas", not blogi, blogi[:5])

b = {"kampas": 0.0, "busena": "rieda", "anim": None, "R": 8, "t": 0.0}
vaizdas = sn.Sniegas.zaisliuko_vaizdas
zingsnis = 2 * math.pi / K
kadrai = [vaizdas(dict(b, kampas=k * zingsnis + d))[0] for k in range(-K, K) for d in (-0.4 * zingsnis, 0.4 * zingsnis)]
t.tikrinti("rodomas artimiausias posūkio kadras (abiem kryptimis)",
           kadrai == [k % K for k in range(-K, K) for _ in range(2)], kadrai[:6])


class Z:
    """15.30: tik tai, ko reikia žaisliuko kirpimo ribai – ant žemės ir ant lango."""
    zaisliuko_ribos_sniege = sn.Sniegas.zaisliuko_ribos_sniege
    be_ismingimo, zaisliuko_sniego_gylis = sn.Sniegas.be_ismingimo, sn.Sniegas.zaisliuko_sniego_gylis

    def pasirinkti(self, *_):
        return [3]  # pažymėta tik „Įsminga“
    pagrindas, sniegas = [100] * 40, [10 + 8 * math.sin(c / 3) for c in range(40)]
    langai = {1: {"l": 31, "t": 200, "h": sniegas}}

    def zaisliuko_atrama(self, b, x):
        l_, y = (0, 100) if b["pav"][0] == "zeme" else (31, 200)
        c = int((x - l_) // sn.STULPELIS)
        return (y - self.sniegas[c], 0, 0, self.sniegas[c]) if 0 <= c < 40 else None


blogi = []
for pav, l_, y in ((("zeme", 0), 0, 100), (("langas", 1), 31, 200)):
    for x0 in range(l_ + 5, l_ + 50, 4):
        b = {"pav": pav, "W": 42, "y": y - 10.0}
        for dx, w, h in sn.snaiges_juostos(Z().zaisliuko_ribos_sniege(b, x0), x0, y - 60, 42, 999):
            blogi += [(pav, x0, q) for q in range(dx, dx + w)
                      if h != int(y - Z.sniegas[(x0 + q - l_) // sn.STULPELIS] + 0.5) - (y - 60)]
t.tikrinti("įsmingantis ir išnyrantis žaisliukas apkerpamas pagal sniego paviršių", not blogi, blogi[:5])
budai = [Z().be_ismingimo({"pav": ("langas", 1), "x": x, "y": 180.0, "r": 6}, "isminga", "susitraukia") for x in (34, 90, 148)]
t.tikrinti("15.31: per lango kraštą kyšantis žaisliukas neįsminga", budai == ["susitraukia", "isminga", "susitraukia"], budai)
n = type("N", (Z,), {"zaisliuko_atrama": lambda *_: None})()  # 15.32: paviršiaus po juo nėra – neturi kur įsmigti
t.tikrinti("15.32: be paviršiaus žaisliukas neįsminga",
           n.be_ismingimo({"pav": ("langas", 1), "x": 90, "y": 180.0, "r": 6}, "isminga", "susitraukia") == "susitraukia")
t.baigti()
