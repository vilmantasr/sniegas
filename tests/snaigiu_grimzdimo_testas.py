"""15.20: nutūpusi snaigė pamažu nugrimzta į sniegą ir nepiešiama žemiau jo (dumu/snaigiu_grimzdimas.py), o dingus
sniegui ar langui po ja – dingsta kartu (dumu/snaigiu_ivykiai.py) – visa programa su netikru Windows API ir tikru Tk (Xvfb)."""
import os, subprocess, sys
cia = os.path.dirname(os.path.abspath(__file__))
SCENOS = (("snaigiu_grimzdimas", 7), ("snaigiu_ivykiai", 8))  # tikslus patikrų kiekis: praleidus dalį – klaida
pr = [subprocess.Popen([sys.executable, "-u", os.path.join(cia, "dumu", "paleisti.py"), sys.argv[1]], text=True,
                       stdout=subprocess.PIPE, stderr=subprocess.STDOUT, encoding="utf-8", errors="replace",
                       env=dict(os.environ, FH="100", PYTHONIOENCODING="utf-8",
                                SCENARIJUS=os.path.join(cia, "dumu", s_ + ".py"))) for s_, _ in SCENOS]
gerai = 0
for (_, kiek), p in zip(SCENOS, pr):
    t = p.communicate(timeout=110)[0]
    gerai += "BAIGTA" in t and t.count("  OK  snaigės") == kiek and "KLAIDA" not in t
    print("\n".join(e for e in t.splitlines() if "snaigės (" in e) + ("" if "BAIGTA" in t else t[-1500:]))
print(f"{gerai}/{len(SCENOS)}")
sys.exit(0 if gerai == len(SCENOS) else 1)
