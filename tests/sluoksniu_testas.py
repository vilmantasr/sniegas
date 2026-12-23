"""14.15: sluoksnių sąveika – glotnios snaigės + eglės/pusnys (dumu/sluoksniai.py) –
visa programa su netikru Windows API ir tikru Tk (Xvfb)."""
import os, subprocess, sys
cia = os.path.dirname(os.path.abspath(__file__))
env = dict(os.environ, SCENARIJUS=os.path.join(cia, "dumu", "sluoksniai.py"), FH="120", PYTHONIOENCODING="utf-8")
r = subprocess.run([sys.executable, "-u", os.path.join(cia, "dumu", "paleisti.py"), sys.argv[1]], capture_output=True,
                   text=True, encoding="utf-8", errors="replace", timeout=140, env=env)
klaidos = [e for e in r.stdout.splitlines() if "KLAIDA " in e]
if klaidos:
    print("\n".join(klaidos))
print(r.stdout[-4000:])
if r.returncode:
    print(r.stderr[-2000:])
    print("0/1")
from _pagalba import baigti_pagal
baigti_pagal(r)
