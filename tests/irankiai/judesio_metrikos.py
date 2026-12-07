import json, sys, statistics as st
for fn in sys.argv[1:]:
    D = json.load(open(fn)); K = D["kadrai"]
    arti, toli = [], []
    vxs_std, jerks, big, vx_all, vy_all = [], [], 0, [], []
    prev2 = prev = None
    for k in K:
        cur = {f[3]: f for f in k["f"]}
        if prev and prev2:
            vx_fr = []
            for i, f in cur.items():
                p, q = prev.get(i), prev2.get(i)
                if not p or not q: continue
                v1 = (f[0]-p[0], f[1]-p[1]); v0 = (p[0]-q[0], p[1]-q[1])
                if max(abs(v1[0]),abs(v1[1]),abs(v0[0]),abs(v0[1])) > 60: continue
                j = ((v1[0]-v0[0])**2 + (v1[1]-v0[1])**2) ** 0.5
                jerks.append(j); big += j > 3
                vx_fr.append(v1[0]); iki = k["b"] - f[1]
                (arti if iki < 140 else toli).append(v1[0]*30); vx_all.append(v1[0]*30); vy_all.append(v1[1]*30)
            if len(vx_fr) > 10: vxs_std.append(st.pstdev(vx_fr)*30)
        prev2, prev = prev, cur
    vj = [k["vejas"] for k in K]
    q = sorted(jerks)
    print(f"{fn}: vėjas {min(vj):.1f}..{max(vj):.1f} (σ {st.pstdev(vj):.2f}) | vx vid {st.mean(vx_all):.1f} px/s, "
          f"vx sklaida tarp snaigių σ {st.mean(vxs_std):.1f} px/s | vy vid {st.mean(vy_all):.1f} | "
          f"vx žemiau 140 px {st.mean(arti):.1f} (σ {st.pstdev(arti):.1f}), aukščiau {st.mean(toli):.1f} (σ {st.pstdev(toli):.1f}) | "
          f"trūkčiojimas |Δv| vid {st.mean(jerks):.2f}, p99 {q[int(len(q)*.99)]:.2f}, >3 px/kadr² {100*big/len(jerks):.2f} %")
