"""Consolida todas as runs (oficiais + revisão) em resultados.json."""
import json, os, re, sys
import numpy as np
from scipy import stats
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from analise import *


def f2(x, d=3):
    """Número no formato brasileiro."""
    s = f"{x:,.{d}f}"
    return s.replace(",", "X").replace(".", ",").replace("X", ".").replace("-", "−")


def pct(x, d=0):
    return f2(100 * x, d).replace("-", "−") + "%"


OF = {
    "reat_auto": "2026-07-25_22-02-46_benchmark_1000", "heur_auto": "2026-07-25_22-21-47_benchmark_1000",
    "art_auto": "2026-07-25_22-46-49_benchmark_1000", "mcts_auto": "2026-07-26_04-38-35_benchmark_1000",
    "ale_auto": "2026-07-25_20-44-08_benchmark_1000", "direto": "2026-07-25_19-50-46_benchmark_1000",
    "vs_heur": "2026-07-25_20-06-57_benchmark_1000", "vs_reat": "2026-07-25_20-26-19_benchmark_1000",
    "mcts_direto": "2026-07-26_04-19-57_benchmark_1000", "d25": "2026-07-26_04-57-04_benchmark_1000",
    "d60": "2026-07-26_05-09-53_benchmark_1000",
}
NEW = {}
for line in open(os.path.join(os.path.dirname(__file__), "runs_log.txt"), encoding="utf-8"):
    label = line.split("|")[0].strip()
    m = re.search(r"runs/(\S+?)\s", line)
    if m:
        NEW[label] = m.group(1)


def jsonable(o):
    if isinstance(o, dict):
        return {k: jsonable(v) for k, v in o.items()}
    if isinstance(o, (list, tuple)):
        return [jsonable(v) for v in o]
    if isinstance(o, (np.floating, np.integer)):
        return o.item()
    return o


R = {"runs_novas": NEW}
# --- autoconfrontos: agregado das 3 instâncias
auto = {}
for k in ("reat_auto", "heur_auto", "art_auto", "mcts_auto", "ale_auto"):
    o, rows = pooled(OF[k]); v, _ = boot_pooled(rows)
    o["ic"] = list(np.percentile(v, [2.5, 97.5])); auto[k] = (o, rows)
for k in ("lambda0_auto", "reatgul_auto", "fixgat_auto", "pesospad_auto", "art3miz_auto", "heur_auto",
          "reat_auto"):
    if k in NEW:
        o, rows = pooled(NEW[k]); v, _ = boot_pooled(rows)
        o["ic"] = list(np.percentile(v, [2.5, 97.5])); auto["new_" + k] = (o, rows)
R["auto"] = {k: v[0] for k, v in auto.items()}
R["neutral"] = {k: list(chi2_wins(auto[k][1])) for k in ("reat_auto", "heur_auto", "art_auto", "mcts_auto")}
# custo por decisão nos autoconfrontos (das reexecuções com turnos)
# diferenças pareadas de SS
pairs = [("art_auto", "reat_auto"), ("art_auto", "heur_auto"), ("art_auto", "mcts_auto")]
for extra in ("new_lambda0_auto", "new_fixgat_auto", "new_pesospad_auto", "new_reatgul_auto"):
    if extra in auto:
        pairs += [(extra, "art_auto"), (extra, "reat_auto"), (extra, "heur_auto")]
R["auto_diff"] = {}
for a, b in pairs:
    d, ci = paired_boot_diff(auto[a][1], auto[b][1])
    R["auto_diff"][f"{a}|{b}"] = [d, *ci]

# --- confrontos diretos
def direto(run):
    o, rows = summary(run)
    res = {"jog": o}
    w, chi, p = chi2_wins(rows); res["chi2"] = [w, chi, p]
    ps, names = [], []
    for a, b in [("verde", "vermelho"), ("verde", "azul"), ("vermelho", "azul")]:
        wa, wb, pv = wins_test(rows, a, b); ps.append(pv); names.append([a, b, wa, wb, pv])
    adj = holm(ps)
    res["pares"] = [n + [ad] for n, ad in zip(names, adj)]
    res["custo_vs"] = {b: list(paired_cost(rows, "verde", b)) for b in ("vermelho", "azul")}
    return res

R["direto"] = {}
for k in ("direto", "vs_heur", "vs_reat", "mcts_direto", "d25", "d60"):
    R["direto"][k] = direto(OF[k])
for k in ("oficial_direto", "lambda0_direto", "fixalvo_direto", "fixgat_direto", "reatgul_direto",
          "fixgat_mcts", "pesospad_direto"):
    if k in NEW:
        R["direto"]["new_" + k] = direto(NEW[k])

# --- custo decomposto (heurística em autoconfronto, ambiente final)
o, rows = pooled(OF["heur_auto"])
R["decomp_heur"] = {"nos": np.mean([r["custo_nodos"] for r in rows]), "los": np.mean([r["custo_los"] for r in rows]),
                    "acoes": np.mean([r["custo_acoes"] for r in rows]), "total": o["custo"]}
for k in ("art_auto", "reat_auto", "mcts_auto"):
    _, rows = auto[k]
    R["decomp_" + k] = {"nos": np.mean([r["custo_nodos"] for r in rows]), "los": np.mean([r["custo_los"] for r in rows]),
                        "acoes": np.mean([r["custo_acoes"] for r in rows])}
for k in ("new_lambda0_auto", "new_reatgul_auto", "new_fixgat_auto", "new_pesospad_auto"):
    if k in auto:
        _, rows = auto[k]
        R["decomp_" + k] = {"nos": np.mean([r["custo_nodos"] for r in rows]), "los": np.mean([r["custo_los"] for r in rows]),
                            "acoes": np.mean([r["custo_acoes"] for r in rows])}

# --- calibração repetida
cal = []
for k in sorted([k for k in NEW if k.startswith("lam_")], key=lambda s: float(s[4:])) + (["heur_tuning"] if "heur_tuning" in NEW else []):
    o, rows = summary(NEW[k], ["verde"])
    o = o["verde"]
    wins = int(round(o["wr"] * o["n"]))
    ci = stats.binomtest(wins, o["n"]).proportion_ci(method="wilson")
    pts = np.mean([r["pontos"] for r in rows if r["jogador"] == "verde"])
    cal.append({"label": k, "pontos": pts, "wr": o["wr"], "ic": [ci.low, ci.high], "custo": o["custo"],
                "wins": wins, "ef": 1000 * o["wr"] / o["custo"]})
def lam_label(k):
    return "Heurística (referência)" if k == "heur_tuning" else k[4:].replace(".", ",")
linhas = []
for c in cal:
    linhas.append([lam_label(c["label"]), f2(c["pontos"], 2), f2(c["wr"], 3),
                   f"[{f2(c['ic'][0], 3)}; {f2(c['ic'][1], 3)}]", f2(c["custo"], 0), f2(c["ef"], 3)])
lam_rows = [c for c in cal if c["label"].startswith("lam_")]
best_wr = max(lam_rows, key=lambda c: c["wr"])
lo_all = max(c["ic"][0] for c in lam_rows); hi_all = min(c["ic"][1] for c in lam_rows)
sel = next(c for c in lam_rows if c["label"] == "lam_0.005")
c0 = next(c for c in lam_rows if c["label"] == "lam_0")
heur = next((c for c in cal if c["label"] == "heur_tuning"), None)
texto = (f"Na versão final do ambiente, o WinRate do modelo variou entre {f2(min(c['wr'] for c in lam_rows), 3)} e "
         f"{f2(max(c['wr'] for c in lam_rows), 3)} ao longo da varredura, com intervalos de confiança que se "
         f"sobrepõem em todos os valores testados: com 200 partidas por valor, nenhuma diferença de eficácia "
         f"entre os valores de λ é estatisticamente distinguível. O custo, ao contrário, cai de forma monotônica "
         f"com λ, de {f2(c0['custo'], 0)} operações (λ = 0) para {f2(lam_rows[-1]['custo'], 0)} (λ = "
         f"{lam_label(lam_rows[-1]['label'])}). O valor adotado, λ = 0,005, permanece dentro do platô de eficácia "
         f"(WinRate de {f2(sel['wr'], 3)}, {f2(sel['custo'], 0)} operações) e foi mantido para preservar a "
         f"comparabilidade com a campanha original; a recalibração mostra, porém, que a escolha de λ é uma "
         f"decisão de orçamento — quanto processamento se aceita gastar — e não de eficácia, pois valores "
         f"maiores economizam mais sem perda mensurável de vitórias neste banco.")
if heur:
    texto += (f" Como referência, a heurística no mesmo banco e contra os mesmos oponentes obteve WinRate de "
              f"{f2(heur['wr'], 3)} com {f2(heur['custo'], 0)} operações.")
R["cal"] = {"linhas": linhas, "raw": cal,
            "nota": "Nota: confronto do modelo (agente verde) contra duas IAs reativas, banco de calibração (200 "
                    "sementes); IC de Wilson; vitórias por mil operações = 1.000 × WinRate ÷ custo médio.",
            "texto": texto}

# --- fração do custo em busca de caminho (heurística, ambiente final)
dh = R["decomp_heur"]
fr = dh["nos"] / dh["total"]
R["frac_nos"] = fr
R["frac_nos_txt"] = f"{pct(fr)} do custo da heurística em autoconfronto"
R["frac_nos_txt_long"] = (f"na versão final do ambiente, {pct(fr)} do custo da heurística em autoconfronto é busca "
                          f"de caminho, e apenas {pct(dh['acoes'] / dh['total'])} é avaliação de ações (na versão "
                          f"usada na calibração original, a busca respondia por 84%)")

# --- comportamento turno a turno (registro estendido)
R["turnos"] = {}
for k in ("oficial_direto_log", "fixalvo_direto_log"):
    if k in NEW:
        R["turnos"][k] = turn_behaviour(NEW[k])


def expo_partindo_livre(run):
    """Fração de turnos que terminam expostos entre os que começam sem nenhum inimigo com linha de visão
    (estado ao fim do turno anterior do mesmo agente). Exposto = linha de visão de inimigo e sem cobertura."""
    model = {r["jogador"]: r["modelo_ia"] for r in load(run)}
    prev, agg = {}, {}
    with open(os.path.join(RUNS, run, "turnos.csv"), encoding="utf-8") as f:
        hdr = next(f).strip().split(",")
        for line in f:
            p = dict(zip(hdr, line.rstrip("\n").split(",")))
            k = (p["id_simulacao"], p["jogador"]); vis = int(p["inimigos_visiveis"])
            exp = vis > 0 and p["protegido"] != "1"
            if prev.get(k) == 0:
                for key in (model[p["jogador"]], model[p["jogador"]] + "|" + (p["regime"] or "-")):
                    a = agg.setdefault(key, [0, 0]); a[0] += 1; a[1] += exp
            prev[k] = vis
    return {k: {"turnos": n, "frac": e / n} for k, (n, e) in agg.items()}


if "oficial_direto_log" in NEW:
    R["expo_livre"] = expo_partindo_livre(NEW["oficial_direto_log"])

# sensibilidade da decomposição ao peso de uma verificação de linha de visão
R["peso_los"] = {}
for w in (1, 2, 5, 8):
    c = lambda d: d["nos"] + w * d["los"] + d["acoes"]
    h_, l_, a_ = R["decomp_heur"], R["decomp_new_lambda0_auto"], R["decomp_art_auto"]
    R["peso_los"][str(w)] = {"share_passo": (c(h_) - c(l_)) / (c(h_) - c(a_)), "frac_nos_heur": h_["nos"] / c(h_)}
R["peso_los_equilibrio"] = (R["decomp_heur"]["nos"] - R["decomp_heur"]["acoes"]) / R["decomp_heur"]["los"]
REEXEC = ("art3miz_auto", "heur_auto", "reat_auto", "oficial_direto", "oficial_direto_log", "fixalvo_direto_log")
R["partidas_reexec"] = sum(int(NEW[k].split("_")[-1]) for k in REEXEC if k in NEW)

# --- valor marginal da computação (confronto com o MCTS)
jm = {v["modelo"]: v for v in R["direto"]["mcts_direto"]["jog"].values()}
R["marginal"] = []
for a_, b_ in (("art3miz_0.1", "heuristica"), ("heuristica", "mcts")):
    dv = (jm[b_]["wr"] - jm[a_]["wr"]) * jm[a_]["n"]; dc = (jm[b_]["custo"] - jm[a_]["custo"]) * jm[a_]["n"]
    R["marginal"].append([a_, b_, dv, dc, dc / dv])

# --- variantes do Art3miz no confronto direto: McNemar exato pareado por semente
def wins_by_seed(run, modelo="art3miz_0.1"):
    return {r["seed"]: r["venceu"] for r in load(run) if r["modelo_ia"] == modelo}
base = wins_by_seed(OF["direto"])
R["mcnemar"] = {}
for k in ("lambda0_direto", "fixalvo_direto", "fixgat_direto", "pesospad_direto"):
    if k in NEW:
        v = wins_by_seed(NEW[k])
        b_ = sum(1 for sd in base if base[sd] == 1 and v[sd] == 0)
        c_ = sum(1 for sd in base if base[sd] == 0 and v[sd] == 1)
        p_ = stats.binomtest(c_, b_ + c_, 0.5).pvalue if b_ + c_ else 1.0
        R["mcnemar"][k] = {"wr_base": np.mean(list(base.values())), "wr_var": np.mean(list(v.values())),
                           "perdeu": b_, "ganhou": c_, "p": p_}

# --- totais
tot = 0
for k, run in NEW.items():
    n = int(run.split("_")[-1])
    tot += n
R["partidas_revisao"] = tot
R["total_partidas"] = 11000 + tot
json.dump(jsonable(R), open(os.path.join(os.path.dirname(__file__), "resultados.json"), "w", encoding="utf-8"),
          indent=1, ensure_ascii=False)
print("ok", tot, sorted(NEW))
