"""15.32: snaigės ir žaisliukai nukerpami tik ten, kur yra sniego (dumu/nukirpimai.py) – visa programa su netikru
Windows API ir tikru Tk (Xvfb): įprastai, be atlaso, lėtais kadrais siaurame ekrane, su dviem
skirtingo aukščio monitoriais ir valytuvui stumiant įsmingantį žaisliuką."""
import os, subprocess, sys
cia = os.path.dirname(os.path.abspath(__file__))
SCENOS = (("1920×1080", "nukirpimai", 4, {}),
          ("be atlaso (didžiulės snaigės)", "nukirpimai", 4, {"BE_ATLASO": "1"}),
          ("1366×768, 15 kadr./s", "nukirpimai", 4, {"LETAI": "1", "EKRANAI": "[((0, 0, 1366, 768), (0, 0, 1366, 728))]"}),
          ("du monitoriai", "nukirpimai", 4,
           {"EKRANAI": "[((0, 0, 1366, 768), (0, 0, 1366, 728)), ((1366, 0, 2966, 900), (1366, 0, 2966, 860))]"}),
          ("valytuvas stumia įsmingantį žaisliuką", "ismingantis", 2, {}))
pr = [subprocess.Popen([sys.executable, "-u", os.path.join(cia, "dumu", "paleisti.py"), sys.argv[1]], text=True,
                       stdout=subprocess.PIPE, stderr=subprocess.STDOUT, encoding="utf-8", errors="replace",
                       env=dict(os.environ, FH="100", PYTHONIOENCODING="utf-8",
                                SCENARIJUS=os.path.join(cia, "dumu", scenarijus + ".py"), **aplinka))
      for _, scenarijus, _, aplinka in SCENOS]
gerai = 0
for (pav, _, kiek, _), p in zip(SCENOS, pr):
    t = p.communicate(timeout=110)[0]
    gerai += "BAIGTA" in t and t.count("  OK  nukirpimai") == kiek and "KLAIDA" not in t
    print(pav)
    print("\n".join(e for e in t.splitlines() if "nukirpimai (" in e) if "BAIGTA" in t else t[-1500:])
print(f"{gerai}/{len(SCENOS)}")
sys.exit(0 if gerai == len(SCENOS) else 1)
