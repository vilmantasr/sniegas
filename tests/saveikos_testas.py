"""13.04: sąveikų testas (dumu/saveikos.py) – visa programa su netikru Windows API ir tikru Tk (Xvfb). Nukritęs senis
pašokdina žaisliukus, gumulas ant senio galvos, pustymas nuo langų, kylantis srautas gūsio priekyje, sniegas ant
eglių."""
import os, subprocess, sys
cia = os.path.dirname(os.path.abspath(__file__))
env = dict(os.environ, SCENARIJUS=os.path.join(cia, "dumu", "saveikos.py"), FH="280", PYTHONIOENCODING="utf-8")
r = subprocess.run([sys.executable, "-u", os.path.join(cia, "dumu", "paleisti.py"), sys.argv[1]], capture_output=True,
                   text=True, encoding="utf-8", errors="replace", timeout=290, env=env)
klaidos = [e for e in r.stdout.splitlines() if "KLAIDA " in e]
if klaidos:
    print("\n".join(klaidos))
print(r.stdout[-6000:])
if r.returncode:
    print(r.stderr[-3000:])
    print("0/1")
from _pagalba import baigti_pagal
baigti_pagal(r)
