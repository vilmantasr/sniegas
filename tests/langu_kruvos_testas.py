"""15.09: ant lango stumiama krūva perpiešiama kas kadrą ir tada, kai žemėje krūvų nėra (15.03–15.08 – tik kas trečią;
dumu/langu_kruva.py) – visa programa su netikru Windows API ir tikru Tk (Xvfb)."""
import os, subprocess, sys
cia = os.path.dirname(os.path.abspath(__file__))
env = dict(os.environ, SCENARIJUS=os.path.join(cia, "dumu", "langu_kruva.py"), FPS="30", PYTHONIOENCODING="utf-8")
r = subprocess.run([sys.executable, "-u", os.path.join(cia, "dumu", "paleisti.py"), sys.argv[1]], capture_output=True,
                   text=True, encoding="utf-8", errors="replace", timeout=140, env=env)
gerai = "  OK " in r.stdout and "KLAIDA" not in r.stdout
print("\n".join(e for e in r.stdout.splitlines() if "krūva" in e) or r.stdout[-1500:] + r.stderr[-1500:])
print("1/1" if gerai else "0/1")
sys.exit(0 if gerai else 1)
