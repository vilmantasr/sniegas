"""13.14: ketvirto audito pataisų bandymai (dumu/audito4.py) – visa programa su netikru Windows API ir tikru Tk (Xvfb)."""
import os, subprocess, sys
cia = os.path.dirname(os.path.abspath(__file__))
env = dict(os.environ, SCENARIJUS=os.path.join(cia, "dumu", "audito4.py"), FH="200")
r = subprocess.run([sys.executable, "-u", os.path.join(cia, "dumu", "paleisti.py"), sys.argv[1]], capture_output=True,
                   text=True, timeout=250, env=env)
print(r.stdout[-6000:])
if r.returncode:
    print(r.stderr[-3000:])
    print("0/1")
from _pagalba import baigti_pagal
baigti_pagal(r)
