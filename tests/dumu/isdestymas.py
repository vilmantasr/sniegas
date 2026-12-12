"""13.86: nustatymų lango išdėstymas – nenukirpti užrašai, nesikertantys valdikliai, langas telpa ekrane. Abi kalbos,
100 / 125 / 150 % mastas. Prasmingiausia paleisti tikrame „Windows“ (tikri šriftai: Segoe UI, lietuviškos raidės).
Pagautų: 13.54 – Papuošimai ir Žiburėliai toje pačioje tinklelio eilutėje (užlipo)."""
from tkinter import messagebox
for _nm in ("showinfo", "showerror", "showwarning"): setattr(messagebox, _nm, lambda *a_, **k: None)
REZ = []
def tikrinti(pav, sal, info=""):
    REZ.append(bool(sal)); print(("  OK  " if sal else "  KLAIDA ") + pav + (f"  [{info}]" if info else ""), flush=True)
TEKSTINIAI = {"Label", "TLabel", "Checkbutton", "TCheckbutton", "Radiobutton", "TRadiobutton", "Button", "TButton",
              "TCombobox", "TSpinbox", "Spinbox"}

def vardas(w):
    for k in ("text",):
        try:
            t = w.cget(k)
            if t: return f"{w.winfo_class()} „{str(t)[:30]}“"
        except tk.TclError:
            pass
    return f"{w.winfo_class()} {str(w)[-25:]}"

def visi(w):
    for ch in w.winfo_children():
        yield ch
        yield from visi(ch)

def rect(w):
    return (w.winfo_rootx(), w.winfo_rooty(), w.winfo_rootx() + w.winfo_width(), w.winfo_rooty() + w.winfo_height())

def tikrinti_langa(zyma):
    root.update(); root.update_idletasks()
    for _ in range(5): root.update(); time.sleep(0.02)
    kirpti, kertasi = [], []
    for w in visi(root):
        if not w.winfo_viewable() or w.winfo_class() in ("Toplevel", "Menu"): continue
        if w.winfo_class() in TEKSTINIAI:
            if w.winfo_width() + 1 < w.winfo_reqwidth() or w.winfo_height() + 1 < w.winfo_reqheight():
                kirpti.append(f"{vardas(w)} {w.winfo_width()}<{w.winfo_reqwidth()}")
        vaikai = [c for c in w.winfo_children() if c.winfo_viewable() and c.winfo_manager() in ("grid", "pack")
                  and c.winfo_width() > 1 and c.winfo_height() > 1]
        for i, a_ in enumerate(vaikai):
            ra = rect(a_)
            for b_ in vaikai[i + 1:]:
                rb = rect(b_)
                dx = min(ra[2], rb[2]) - max(ra[0], rb[0]); dy = min(ra[3], rb[3]) - max(ra[1], rb[1])
                if dx > 1 and dy > 1:
                    kertasi.append(f"{vardas(a_)} × {vardas(b_)} ({dx}×{dy})")
    tikrinti(f"{zyma}: nenukirpti užrašai / laukeliai", not kirpti, f"{len(kirpti)}: {kirpti[:4]}")
    tikrinti(f"{zyma}: valdikliai nesikerta", not kertasi, f"{len(kertasi)}: {kertasi[:4]}")
    sr = a.lango_darbo_sritis()
    if sr:
        W, H = root.winfo_width() + 16, root.winfo_height() + 40
        tikrinti(f"{zyma}: langas telpa ekrano darbo srityje", W <= sr[2] - sr[0] and H <= sr[3] - sr[1],
                 f"{W}×{H} į {sr[2] - sr[0]}×{sr[3] - sr[1]}")

a.rodyti_nustatymus()
bazinis = float(root.tk.call("tk", "scaling"))
for mastas in (1.0, 1.25, 1.5):
    root.tk.call("tk", "scaling", bazinis * mastas)
    for kalba in ("lt", "en"):
        a.n["kalba"] = kalba; sn.nustatyti_kalba(kalba)
        a.kurti_sasaja(); a.pritaikyti_lango_dydi()
        tikrinti_langa(f"{kalba.upper()} {int(mastas * 100)} %")
root.tk.call("tk", "scaling", bazinis)
a.n["kalba"] = "lt"; sn.nustatyti_kalba("lt")
print(f"{sum(REZ)}/{len(REZ)}")
a.baigti()
