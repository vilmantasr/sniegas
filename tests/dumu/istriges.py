# Įstrigęs (per didelis) kopijavimo kainos įvertis turi atsistatyti: SCENARIJUS=tests/dumu/istriges.py paleisti.py x.pyw
laikas = [time.perf_counter()]
sn.time.perf_counter = lambda: laikas[0]
a.kadras = lambda: None
random.seed(3)
for i in range(90):
    laikas[0] += 1/30; a._kadras()
a.kaina_pilno_atst = 1.6; a.kaina_atstatymo = 0.0488; a.pilni_atst_is_eiles = 0
a.kaina_pilno = 1.0; a.kaina_staciakampio = 0.5; a.pilni_is_eiles = 0
pil = []; ek = []
for i in range(400):
    laikas[0] += 1/30; a._kadras()
    if a.kaina_pilno_atst: a.kaina_pilno_atst = 1.6   # tikro Windows kaina (netikras GDI matuoja ~0)
    if a.kaina_pilno: a.kaina_pilno = 1.0
    pil.append(a._atst_pilnas); ek.append(a._ekrano_kv == 1)
print("atstatymas: pilnų", sum(pil[:60]), "/60 pradžioje,", sum(pil[-100:]), "/100 pabaigoje; įvertis µs", round(a.kaina_atstatymo*1000, 1))
print("ekranas: pilnų", sum(ek[:60]), "/60,", sum(ek[-100:]), "/100 pabaigoje; įvertis µs", round(a.kaina_staciakampio*1000, 1))
