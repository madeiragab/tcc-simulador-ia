import json, os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
plt.rcParams.update({"font.family": "Times New Roman", "font.size": 10})
R = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "resultados.json"), encoding="utf-8"))
L = [("Heurística", "decomp_heur"), ("Art3miz\nλ = 0", "decomp_new_lambda0_auto"),
     ("Art3miz 0.1\nλ = 0,005", "decomp_art_auto"), ("Reativa", "decomp_reat_auto"),
     ("Reativa\ngulosa", "decomp_new_reatgul_auto")]
L = [(n, k) for n, k in L if k in R]
nos = [R[k]["nos"] for _, k in L]; los = [R[k]["los"] for _, k in L]; ac = [R[k]["acoes"] for _, k in L]
x = range(len(L))
fig, ax = plt.subplots(figsize=(6.6, 3.2))
ax.bar(x, nos, color="#1f4e79", label="Nós de busca de caminho")
ax.bar(x, los, bottom=nos, color="#8faadc", label="Linha de visão")
ax.bar(x, ac, bottom=[a + b for a, b in zip(nos, los)], color="#bfbfbf", label="Avaliação de ações")
for i in x:
    t = nos[i] + los[i] + ac[i]
    ax.text(i, t + 10, f"{t:.0f}".replace(".", ","), ha="center", fontsize=9)
ax.set_xticks(list(x), [n for n, _ in L]); ax.set_ylabel("Operações por partida")
ax.spines["top"].set_visible(False); ax.spines["right"].set_visible(False)
ax.legend(frameon=False, fontsize=8, loc="upper right")
os.makedirs(os.path.join(os.path.dirname(os.path.abspath(__file__)), "fig"), exist_ok=True); fig.tight_layout(); fig.savefig(os.path.join(os.path.dirname(os.path.abspath(__file__)), "fig", "fig_ablacao.png"), dpi=300)
