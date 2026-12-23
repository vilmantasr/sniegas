"""15.27–15.28: užrakinta nustatymų rinkmena ir svetimos .json importas – naudotojo nustatymai neprarandami."""
import json
import pathlib
import tempfile
from unittest import mock

from _pagalba import Tikrintojas, baze, uzkrauti

sn = uzkrauti()
B = baze(sn)
t = Tikrintojas()
skaityti, pervadinti = pathlib.Path.read_text, pathlib.Path.replace


def bandymas(kartu, atrakinta_saugant):
    """Rinkmena (senių – 5) neperskaitoma pirmus `kartu` kartų ir nepervadinama; grąžina, kas liko po išsaugojimo."""
    f = pathlib.Path(tempfile.mkdtemp()) / "sniegas_nustatymai.json"
    n = sn.numatytieji()
    n["senio_kiekis"] = 5
    f.write_text(json.dumps(n), encoding="utf-8")
    sn.NUSTATYMU_BYLA = sn.VIETINE_BYLA = f
    k, uzrakinta = [0], [True]

    def rt(s, *a, **kw):
        k[0] += s == f
        if s == f and k[0] <= kartu:
            raise PermissionError(13, "užrakinta")
        return skaityti(s, *a, **kw)

    def rp(s, kur):
        if uzrakinta[0] and f in (s, pathlib.Path(kur)):
            raise PermissionError(13, "užrakinta")
        return pervadinti(s, kur)
    with mock.patch.object(pathlib.Path, "read_text", rt), mock.patch.object(pathlib.Path, "replace", rp), \
            mock.patch.object(sn, "messagebox"):
        o = B(testas=None, saugojimo_klaida_parodyta=False)
        o.n = o.ikelti_nustatymus()
        ikelta = o.n["senio_kiekis"]
        uzrakinta[0] = not atrakinta_saugant
        o.issaugoti()
        o.n["senio_kiekis"] = 3
        o.issaugoti()
    bad = f.with_suffix(".json.bad")
    return ikelta, json.loads(skaityti(f, encoding="utf-8"))["senio_kiekis"], \
        json.loads(skaityti(bad, encoding="utf-8"))["senio_kiekis"] if bad.exists() else None


numat = sn.numatytieji()["senio_kiekis"]
r = bandymas(2, True)
t.tikrinti("trumpam užrakinta – perskaitoma pakartotinai", r == (5, 3, None), r)
r = bandymas(99, False)
t.tikrinti("visą laiką užrakinta – seni nustatymai lieka", r == (numat, 5, None), r)
r = bandymas(99, True)
t.tikrinti("atrakinta vėliau – seni lieka .bad kopijoje, nauji įrašomi", r == (numat, 3, 5), r)

for pav, turinys, tinka in (("svetima", {"name": "kita programa"}, False), ("tuščia", {}, False),
                            ("dalis nustatymų", {"senio_kiekis": 4}, True),
                            ("vien senas raktas", {next(iter(sn.SENI_RAKTAI)): 1}, True)):
    s = pathlib.Path(tempfile.mkdtemp()) / "x.json"
    s.write_text(json.dumps(turinys), encoding="utf-8")
    with mock.patch.object(sn, "messagebox") as mb:
        n = B().ikelti_nustatymus(importuojama=s)
        t.tikrinti(f"importas: {pav}", (n is not None) == tinka and mb.showerror.called != tinka)
t.baigti()
