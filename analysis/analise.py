"""Análises pós-banca sobre as runs do simulador (oficiais e novas)."""
import csv, os, sys, json
from collections import defaultdict
import numpy as np
from scipy import stats

RUNS = os.path.join(os.path.dirname(__file__), "..", "data", "runs")
COLORS = ["verde", "vermelho", "azul"]


def load(run):
    path = os.path.join(RUNS, run, "partidas.csv")
    rows = list(csv.DictReader(open(path, encoding="utf-8")))
    for r in rows:
        for k in ("venceu", "pontos", "turnos", "dano_causado", "dano_recebido", "custo_total",
                  "custo_los", "custo_nodos", "custo_acoes"):
            r[k] = int(r[k])
        r["damage_ratio"] = float(r["damage_ratio"])
        r["cover_usage"] = float(r["cover_usage"])
        r["empate"] = r["vencedor"] == "empate"
        r["seed"] = int(r["seed"])
        r["id"] = int(r["id_simulacao"])
    return rows


def decisions(run):
    """Decisões (turnos agidos) por (id, jogador), a partir do turnos.csv."""
    path = os.path.join(RUNS, run, "turnos.csv")
    if not os.path.exists(path):
        return None
    d = defaultdict(int)
    with open(path, encoding="utf-8") as f:
        next(f)
        for line in f:
            p = line.split(",", 5)
            d[(int(p[0]), p[3])] += 1
    return d


def ss(rows):
    n = len(rows)
    wins = sum(r["venceu"] for r in rows)
    ttv = [r["turnos"] for r in rows if r["venceu"]] + [100 for r in rows if r["empate"]]
    ttv_m = np.mean(ttv) if ttv else 100.0
    dr = np.mean([r["damage_ratio"] for r in rows])
    cu = np.mean([r["cover_usage"] for r in rows])
    c = np.mean([r["custo_total"] for r in rows])
    return (0.30 * wins / n + 0.20 * dr / (1 + dr) + 0.20 * cu
            + 0.20 * (100 - min(ttv_m, 100)) / 100 + 0.10 * 1000 / (1000 + c))


def summary(run, players=COLORS):
    rows = load(run)
    dec = decisions(run)
    out = {}
    for p in players:
        pr = [r for r in rows if r["jogador"] == p]
        o = {
            "modelo": pr[0]["modelo_ia"], "n": len(pr),
            "wr": np.mean([r["venceu"] for r in pr]),
            "custo": np.mean([r["custo_total"] for r in pr]),
            "ss": ss(pr),
            "empates": np.mean([r["empate"] for r in pr]),
            "elim": np.mean([r["dano_recebido"] >= 100 for r in pr]),
            "dano_c": np.mean([r["dano_causado"] for r in pr]),
            "dano_r": np.mean([r["dano_recebido"] for r in pr]),
            "cu": np.mean([r["cover_usage"] for r in pr]),
            "dr": np.mean([r["damage_ratio"] for r in pr]),
            "nos": np.mean([r["custo_nodos"] for r in pr]),
            "los": np.mean([r["custo_los"] for r in pr]),
            "acoes": np.mean([r["custo_acoes"] for r in pr]),
            "pontos": np.mean([r["pontos"] for r in pr]),
        }
        ttv = [r["turnos"] for r in pr if r["venceu"]] + [100 for r in pr if r["empate"]]
        o["ttv"] = np.mean(ttv)
        if dec is not None:
            tot_dec = sum(dec[(r["id"], p)] for r in pr)
            o["decisoes"] = tot_dec / len(pr)
            o["custo_por_decisao"] = sum(r["custo_total"] for r in pr) / tot_dec
        out[p] = o
    return out, rows


def pooled(run):
    """Autoconfronto: as três instâncias juntas (3.000 linhas)."""
    rows = load(run)
    dec = decisions(run)
    o = {"ss": ss(rows), "wr": np.mean([r["venceu"] for r in rows]),
         "custo": np.mean([r["custo_total"] for r in rows]),
         "empates": np.mean([r["empate"] for r in rows]) ,
         "elim": np.mean([r["dano_recebido"] >= 100 for r in rows])}
    ttv = [r["turnos"] for r in rows if r["venceu"]] + [100 for r in rows if r["empate"]]
    o["ttv"] = np.mean(ttv)
    o["dr"] = np.mean([r["damage_ratio"] for r in rows]); o["cu"] = np.mean([r["cover_usage"] for r in rows])
    if dec is not None:
        o["custo_por_decisao"] = sum(r["custo_total"] for r in rows) / sum(dec.values())
        o["decisoes"] = sum(dec.values()) / len(rows)
    return o, rows


def by_seed(rows):
    d = defaultdict(list)
    for r in rows:
        d[r["seed"]].append(r)
    return d


def boot_pooled(rows, B=2000, rng=None, seeds=None):
    """Bootstrap por semente (as 3 linhas da partida juntas)."""
    rng = rng or np.random.default_rng(2026)
    g = by_seed(rows)
    keys = seeds if seeds is not None else sorted(g)
    vals = []
    idx_all = rng.integers(0, len(keys), size=(B, len(keys)))
    for idx in idx_all:
        sample = [r for i in idx for r in g[keys[i]]]
        vals.append(ss(sample))
    return np.array(vals), idx_all


def paired_boot_diff(rows_a, rows_b, B=2000, seed=2026):
    """Diferença de SS (A − B) com as MESMAS sementes reamostradas nos dois lotes."""
    rng = np.random.default_rng(seed)
    ga, gb = by_seed(rows_a), by_seed(rows_b)
    keys = sorted(set(ga) & set(gb))
    diffs = []
    for _ in range(B):
        idx = rng.integers(0, len(keys), size=len(keys))
        sa = [r for i in idx for r in ga[keys[i]]]
        sb = [r for i in idx for r in gb[keys[i]]]
        diffs.append(ss(sa) - ss(sb))
    diffs = np.array(diffs)
    return ss(rows_a) - ss(rows_b), np.percentile(diffs, [2.5, 97.5])


def wins_test(rows, a, b):
    """Binomial condicional: partidas vencidas por a ou b."""
    wa = sum(r["venceu"] for r in rows if r["jogador"] == a)
    wb = sum(r["venceu"] for r in rows if r["jogador"] == b)
    p = stats.binomtest(wa, wa + wb, 0.5).pvalue
    return wa, wb, p


def chi2_wins(rows):
    w = [sum(r["venceu"] for r in rows if r["jogador"] == c) for c in COLORS]
    chi, p = stats.chisquare(w)
    return w, chi, p


def holm(pvals):
    order = np.argsort(pvals)
    m = len(pvals)
    adj = [0] * m
    running = 0
    for rank, i in enumerate(order):
        running = max(running, min(1, (m - rank) * pvals[i]))
        adj[i] = running
    return adj


def paired_cost(rows, a, b):
    ga = {r["seed"]: r["custo_total"] for r in rows if r["jogador"] == a}
    gb = {r["seed"]: r["custo_total"] for r in rows if r["jogador"] == b}
    k = sorted(ga)
    x = np.array([ga[s] for s in k]); y = np.array([gb[s] for s in k])
    t = stats.ttest_rel(x, y)
    d = (x - y).mean() / (x - y).std(ddof=1)
    return (x - y).mean(), t.pvalue, d


if __name__ == "__main__":
    pass


def turn_behaviour(run):
    """Comportamento por modelo a partir do turnos.csv estendido (regime e resultado do disparo).

    Exposto = ao fim do turno, ao menos um inimigo vivo a até o alcance e com linha de visão,
    sem cobertura adjacente. Disparo falho = tentou atacar (dano_tiro >= 0) e causou 0.
    """
    rows = load(run)
    model = {}
    for r in rows:
        model[r["jogador"]] = r["modelo_ia"]
    path = os.path.join(RUNS, run, "turnos.csv")
    agg = defaultdict(lambda: defaultdict(float))
    with open(path, encoding="utf-8") as f:
        hdr = next(f).strip().split(",")
        if "regime" not in hdr:
            return None
        for line in f:
            p = dict(zip(hdr, line.rstrip("\n").split(",")))
            m = model[p["jogador"]]
            reg = p["regime"] or "—"
            vis = int(p["inimigos_visiveis"]); prot = p["protegido"] == "1"; tiro = int(p["dano_tiro"])
            for key in ((m, "total"), (m, reg)):
                a = agg[key]
                a["turnos"] += 1
                a["exposto"] += (vis > 0 and not prot)
                a["exposto2"] += (vis >= 2)
                a["contato"] += (vis > 0)
                a["tentou"] += (tiro >= 0)
                a["falhou"] += (tiro == 0)
                a["acertou"] += (tiro > 0)
    out = {}
    for (m, reg), a in agg.items():
        t = a["turnos"]
        out.setdefault(m, {})[reg] = {
            "turnos": int(t), "frac_exposto": a["exposto"] / t, "frac_exposto2": a["exposto2"] / t,
            "frac_contato": a["contato"] / t, "tentativas": int(a["tentou"]),
            "falhas": int(a["falhou"]), "acertos": int(a["acertou"]),
            "taxa_falha": a["falhou"] / a["tentou"] if a["tentou"] else 0.0,
        }
    return out
