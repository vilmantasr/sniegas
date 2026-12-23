# 15.09: kiek kadrų ant lango stumiama krūva perpiešiama (žemėje krūvų nėra): SCENARIJUS=… paleisti.py x.pyw
laikas=[time.perf_counter()]
sn.time.perf_counter=lambda: laikas[0]
a.kadras=lambda: None
random.seed(5)
FPS=int(os.environ.get("FPS","60"))
def enum(cb,lp):
    a.langu_sarasas.append((1,(200,300,1734,1000),False)); return 1
SPEC["EnumWindows"]=enum
nn=dict(sn.numatytieji()); nn.update(sniego_senis=False,egles=False,zaisliukai=False,valytuvai=True,valytuvu_kiekis=2,kaupti_apacioje=False,kaupti_languose=True,fps=FPS)
a.taikyti_nustatymus(nn); a.langai_judejo=True
for i in range(FPS*3):
    laikas[0]+=1/FPS; a._kadras()
for st in a.langai.values():
    for c in range(len(st["h"])): st["h"][c]=9.0
psk=[]
o=a.perpiesti_statini
def ps(s):
    psk.append(s); return o(s)
a.perpiesti_statini=ps
stumia=piesta=0; be=0; did=0
for i in range(FPS*20):
    psk.clear(); x0={id(e):e["x"] for e in a.valytuvai}
    laikas[0]+=1/FPS; a._kadras()
    if i%30==0: root.update()
    for e in a.valytuvai:
        st=e.get("st")
        if st is None or not a.valyt_stumia_lange(e,st) or x0.get(id(e))==e["x"]: continue
        stumia+=1; pr=e["x"]+e["kryptis"]*(a.valyt_pus()+3)
        if any(s is None or s[0]<=pr<=s[2] and s[1]<=st["t"]<=s[3]+3 for s in psk): piesta+=1; be=0
        else: be+=1; did=max(did,be)
print("  OK " if stumia > 100 and piesta >= 0.95 * stumia and did <= 2 else "  KLAIDA",
      f"ant lango stumiama krūva perpiešiama kas kadrą [{piesta} iš {stumia}, ilgiausiai be perpiešimo {did}]")
