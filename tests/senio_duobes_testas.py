"""15.34: iš aukštai nukritęs senis palieka sniege duobę (dumu/senio_duobe.py) – visa programa su netikru Windows API."""
import os, subprocess, sys
cia = os.path.dirname(os.path.abspath(__file__))
KIEK = 7  # tikslus patikrų kiekis: praleidus dalį – klaida
t = subprocess.run([sys.executable, "-u", os.path.join(cia, "dumu", "paleisti.py"), sys.argv[1]], text=True, timeout=110,
                   stdout=subprocess.PIPE, stderr=subprocess.STDOUT, encoding="utf-8", errors="replace",
                   env=dict(os.environ, FH="100", PYTHONIOENCODING="utf-8",
                            SCENARIJUS=os.path.join(cia, "dumu", "senio_duobe.py"))).stdout
print("\n".join(e for e in t.splitlines() if "duobė" in e) + ("" if "BAIGTA" in t else t[-1500:]))
gerai = t.count("  OK  duobė")
print(f"{gerai}/{KIEK}")
sys.exit(0 if gerai == KIEK and "KLAIDA" not in t and "BAIGTA" in t else 1)
