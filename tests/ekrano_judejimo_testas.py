"""13.86: ekrano senių ėjimo tolygumas (dumu/ekrano_judejimas.py) – visa programa su tikru Tk (Xvfb)."""
import os, subprocess, sys
cia = os.path.dirname(os.path.abspath(__file__))
env = dict(os.environ, SCENARIJUS=os.path.join(cia, "dumu", "ekrano_judejimas.py"), FH="500")
r = subprocess.run([sys.executable, "-u", os.path.join(cia, "dumu", "paleisti.py"), sys.argv[1]], capture_output=True,
                   text=True, timeout=900, env=env)
print(r.stdout[-6000:])
if r.returncode:
    print(r.stderr[-3000:])
    print("0/1")
pask = (r.stdout.strip().splitlines() or ["0/1"])[-1]
sys.exit(0 if r.returncode == 0 and "/" in pask and pask.split("/")[0] == pask.split("/")[1] else 1)
