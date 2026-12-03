import re, os, sys
import numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from scipy import stats
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from analise import load, ss
plt.rcParams.update({"font.family": "Times New Roman", "font.size": 10})
NAVY, GREY = "#1f4e79", "#7f7f7f"
NEW = {}
for line in open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "runs_log.txt"), encoding="utf-8"):
    m = re.search(r"runs/(\S+?)\s", line)
    if m: NEW[line.split("|")[0].strip()] = m.group(1)
labs = sorted([k for k in NEW if k.startswith("lam_")], key=lambda s: float(s[4:]))
lam, wr, lo, hi, cost, sc = [], [], [], [], [], []
for k in labs:
    rows = [r for r in load(NEW[k]) if r["jogador"] == "verde"]
    w = sum(r["venceu"] for r in rows); n = len(rows)
    ci = stats.binomtest(w, n).proportion_ci(method="wilson")
    lam.append(float(k[4:])); wr.append(w / n); lo.append(ci.low); hi.append(ci.high)
    cost.append(np.mean([r["custo_total"] for r in rows])); sc.append(ss(rows))
h = [r for r in load(NEW["heur_tuning"]) if r["jogador"] == "verde"]
hc, hs, hw = np.mean([r["custo_total"] for r in h]), ss(h), np.mean([r["venceu"] for r in h])
fig, (a, b) = plt.subplots(1, 2, figsize=(7.2, 3.0))
x = np.arange(len(lam))
a.bar(x, cost, color=GREY, width=0.6, label="Custo médio")
a.set_xticks(x, [str(l).replace(".", ",") for l in lam]); a.set_xlabel("λ"); a.set_ylabel("Operações por partida")
a2 = a.twinx()
a2.errorbar(x, wr, yerr=[np.array(wr) - lo, np.array(hi) - wr], color=NAVY, marker="o", capsize=3, label="WinRate (IC 95%)")
a2.set_ylim(0, 0.45); a2.set_ylabel("WinRate")
a.set_title("(a) Custo e WinRate em função de λ", fontsize=10)
hl = a.get_legend_handles_labels(); hl2 = a2.get_legend_handles_labels()
a.legend(hl[0] + hl2[0], hl[1] + hl2[1], loc="upper center", bbox_to_anchor=(0.5, -0.2), ncol=2, fontsize=8, frameon=False)
b.plot(cost, sc, color=NAVY, marker="o")
seen = {}
for c, s_, l in zip(cost, sc, lam):
    seen.setdefault((round(c), round(s_, 4)), []).append(str(l).replace(".", ","))
for (c, s_), ls_ in seen.items():
    b.annotate("λ = " + " e ".join(ls_), (c, s_), textcoords="offset points", xytext=(5, 4), fontsize=8)
b.scatter([hc], [hs], color=GREY, marker="s"); b.annotate("Heurística", (hc, hs), textcoords="offset points", xytext=(-40, -14), fontsize=8)
sel = lam.index(0.005); b.scatter([cost[sel]], [sc[sel]], s=120, facecolors="none", edgecolors=NAVY)
b.set_xlim(200, 860); b.set_xlabel("Custo médio (operações por partida)"); b.set_ylabel("StrategicScore")
b.set_title("(b) Escore composto × custo", fontsize=10)
for ax in (a, a2, b):
    ax.spines["top"].set_visible(False)
from matplotlib.ticker import FuncFormatter
for ax, d in ((a2, 1), (b, 3)):
    ax.yaxis.set_major_formatter(FuncFormatter(lambda v, _, d=d: f"{v:.{d}f}".replace(".", ",")))
fig.tight_layout(); os.makedirs("fig", exist_ok=True); fig.savefig("fig/fig_cal_final.png", dpi=300)
print([round(v, 3) for v in sc], [round(v) for v in cost], round(hs, 3), round(hc), round(hw, 3))
