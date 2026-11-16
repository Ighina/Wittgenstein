"""Evaluation: judge every (model, run, condition, paper), then aggregate the plan's metrics."""
from __future__ import annotations

import csv
import json
import statistics
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from typing import Any

from ..schema import (ROUTES_BY_PROPOSITION_TYPE, ROUTES_BY_RELATION_TYPE,
                      ROUTES_BY_SPOT_CATEGORY, SPOT_CATEGORIES)
from ..verification.conditions import CONDITIONS
from .groundtruth import load_ground_truth, paper_registry
from .judge import judge_predictions


def _read(path: Path) -> Any:
    return json.loads(path.read_text(encoding="utf-8"))


def score_paper(gt: list[dict[str, Any]], preds: list[dict[str, Any]],
                pairs: list[dict[str, Any]]) -> dict[str, Any]:
    """Per-paper counts from judge pairs."""
    detected, localised, loc_hit, cat_ok = set(), set(), set(), set()
    tp_preds = set()
    matched_routes: dict[int, list[str | None]] = defaultdict(list)
    confusion: list[tuple[str, str]] = []
    gt_by_id = {g["gt_id"]: g for g in gt}
    for p in pairs:
        g, i = p["gt_id"], p["pred_index"]
        if p["location_match"]:
            loc_hit.add(g)
        if p["same_error"]:
            detected.add(g)
            tp_preds.add(i)
            matched_routes[g].append(preds[i].get("verification_route"))
            confusion.append((gt_by_id[g]["category"], preds[i]["error_category"]))
            if p["location_match"]:
                localised.add(g)
            if preds[i]["error_category"] == gt_by_id[g]["category"]:
                cat_ok.add(g)
    return {
        "n_gt": len(gt), "n_pred": len(preds), "detected": sorted(detected),
        "localised": sorted(localised), "location_hit": sorted(loc_hit),
        "category_correct": sorted(cat_ok), "tp_preds": sorted(tp_preds),
        "matched_routes": {str(k): v for k, v in matched_routes.items()},
        "confusion": confusion,
        "pred_conf": [(p["confidence"], i in tp_preds) for i, p in enumerate(preds)],
        "gt_categories": {str(g["gt_id"]): g["category"] for g in gt},
    }


def calibration(conf_labels: list[tuple[float, bool]], bins: int = 5) -> dict[str, Any]:
    if not conf_labels:
        return {"ece": None, "brier": None, "n": 0}
    n = len(conf_labels)
    brier = sum((c - (1.0 if y else 0.0)) ** 2 for c, y in conf_labels) / n
    ece = 0.0
    for b in range(bins):
        lo, hi = b / bins, (b + 1) / bins
        grp = [(c, y) for c, y in conf_labels if (lo <= c < hi) or (b == bins - 1 and c == 1.0)]
        if grp:
            acc = sum(1 for _, y in grp if y) / len(grp)
            avg = sum(c for c, _ in grp) / len(grp)
            ece += len(grp) / n * abs(acc - avg)
    return {"ece": round(ece, 4), "brier": round(brier, 4), "n": n}


def aggregate_run(papers: dict[str, dict[str, Any]]) -> dict[str, Any]:
    """Metrics for one (model, condition, run) over its scored papers."""
    n_papers = len(papers)
    n_gt = sum(p["n_gt"] for p in papers.values())
    n_pred = sum(p["n_pred"] for p in papers.values())
    det = sum(len(p["detected"]) for p in papers.values())
    loc = sum(len(p["localised"]) for p in papers.values())
    hit = sum(len(p["location_hit"]) for p in papers.values())
    cat = sum(len(p["category_correct"]) for p in papers.values())
    tp = sum(len(p["tp_preds"]) for p in papers.values())
    per_cat_total: Counter = Counter()
    per_cat_det: Counter = Counter()
    route_ok = route_n = 0
    conf: list[tuple[float, bool]] = []
    for p in papers.values():
        conf += [tuple(x) for x in p["pred_conf"]]
        for gid, c in p["gt_categories"].items():
            per_cat_total[c] += 1
            if int(gid) in p["detected"]:
                per_cat_det[c] += 1
                routes = [r for r in p["matched_routes"].get(gid, []) if r]
                if routes:
                    route_n += 1
                    route_ok += any(r in ROUTES_BY_SPOT_CATEGORY.get(c, []) for r in routes)
    recall = det / n_gt if n_gt else 0.0
    precision = tp / n_pred if n_pred else 0.0
    return {
        "n_papers": n_papers, "n_gt": n_gt, "n_pred": n_pred,
        "paper_detection_rate": round(sum(1 for p in papers.values() if p["detected"])
                                      / n_papers, 4) if n_papers else 0.0,
        "recall": round(recall, 4),
        "precision": round(precision, 4),
        "f1": round(2 * precision * recall / (precision + recall), 4)
        if precision + recall else 0.0,
        "localisation_accuracy": round(loc / n_gt, 4) if n_gt else 0.0,
        "location_hit_rate": round(hit / n_gt, 4) if n_gt else 0.0,
        "category_accuracy": round(cat / det, 4) if det else None,
        "route_accuracy_on_detected": round(route_ok / route_n, 4) if route_n else None,
        "preds_per_paper": round(n_pred / n_papers, 3) if n_papers else 0.0,
        "calibration": calibration(conf),
        "recall_by_category": {c: {"detected": per_cat_det[c], "total": per_cat_total[c],
                                   "recall": round(per_cat_det[c] / per_cat_total[c], 4)}
                               for c in SPOT_CATEGORIES if per_cat_total[c]},
        "cost_usd_per_paper": round(sum(p.get("cost_usd") or 0 for p in papers.values())
                                    / n_papers, 4) if n_papers else None,
        "latency_s_per_paper": round(sum(p.get("duration_s") or 0 for p in papers.values())
                                     / n_papers, 1) if n_papers else None,
    }


def graph_metrics(graphs: list[dict[str, Any]], verified: list[dict[str, Any]]
                  ) -> dict[str, Any]:
    """Graph validity + secondary metrics over the graphs of one (model, run)."""
    if not graphs:
        return {}

    def mean(xs: list[float]) -> float | None:
        xs = [x for x in xs if x is not None]
        return round(sum(xs) / len(xs), 4) if xs else None

    route_ok = route_n = 0
    not_machine = human = items = 0
    for g in graphs:
        for n in g["nodes"]:
            route_n += 1
            route_ok += n["verification_route"] in ROUTES_BY_PROPOSITION_TYPE[n["proposition_type"]]
        for e in g["edges"]:
            route_n += 1
            route_ok += e["verification_route"] in ROUTES_BY_RELATION_TYPE.get(
                e["relation_type"], [])
        for it in g["nodes"] + g["edges"]:
            items += 1
            plan = it.get("verification_plan") or {}
            not_machine += plan.get("verifiability") == "NOT_MACHINE_VERIFIABLE"
            human += it["verification_route"] == "HUMAN_REVIEW_REQUIRED"
    guards: Counter = Counter()
    for g in graphs:
        for v in g["audit"].get("guard_violations", []):
            guards[v["guard"]] += 1
    out = {
        "n_graphs": len(graphs),
        "nodes_mean": mean([len(g["nodes"]) for g in graphs]),
        "edges_mean": mean([len(g["edges"]) for g in graphs]),
        "schema_valid_rate": mean([1.0 if g["audit"].get("schema_valid") else 0.0
                                   for g in graphs]),
        "provenance_coverage": mean([g["audit"].get("provenance_coverage") for g in graphs]),
        "exact_span_rate": mean([g["audit"].get("exact_span_rate") for g in graphs]),
        "referential_integrity_rate": mean([1.0 if g["audit"].get("referential_integrity")
                                            else 0.0 for g in graphs]),
        "guard_violations_per_graph": round(sum(guards.values()) / len(graphs), 2),
        "guard_violations_by_type": dict(guards),
        "isolated_node_fraction": mean([len(g["audit"].get("isolated_nodes", []))
                                        / max(1, len(g["nodes"])) for g in graphs]),
        "route_type_consistency": round(route_ok / route_n, 4) if route_n else None,
        "not_machine_verifiable_fraction": round(not_machine / items, 4) if items else None,
        "human_review_fraction": round(human / items, 4) if items else None,
        "build_cost_usd_per_paper": mean([g.get("generator", {}).get("cost_usd")
                                          for g in graphs]),
        "build_latency_s_per_paper": mean([g.get("generator", {}).get("duration_s")
                                           for g in graphs]),
    }
    if verified:
        fail_e = tot_e = math_n = attempted = cands = 0
        status: Counter = Counter()
        for g in verified:
            for e in g["edges"]:
                tot_e += 1
                fail_e += (e["status"] in ("FAILED", "INCONSISTENT", "CONTRADICTED")
                           or e.get("verdict") == "UNSUPPORTED")
            for n in g["nodes"]:
                status[n["status"]] += 1
                if n["verification_route"] == "MATHEMATICAL_DEDUCTION":
                    math_n += 1
                    ver = n.get("verification") or {}
                    attempted += bool(ver.get("formalisation_attempted"))
                    cands += bool(ver.get("lean_candidate"))
        total_nodes = sum(status.values())
        out.update({
            "unsupported_edge_fraction": round(fail_e / tot_e, 4) if tot_e else None,
            "formalisation_attempt_rate": round(attempted / math_n, 4) if math_n else None,
            "lean_candidate_rate": round(cands / math_n, 4) if math_n else None,
            "node_status_fraction": {k: round(v / total_nodes, 4) for k, v in status.items()},
        })
    return out


def _mean_std(values: list[float | None]) -> dict[str, Any]:
    xs = [v for v in values if v is not None]
    if not xs:
        return {"mean": None, "std": None, "n": 0}
    return {"mean": round(statistics.mean(xs), 4),
            "std": round(statistics.stdev(xs), 4) if len(xs) > 1 else 0.0, "n": len(xs)}


SCALARS = ["paper_detection_rate", "recall", "precision", "f1", "localisation_accuracy",
           "location_hit_rate", "category_accuracy", "route_accuracy_on_detected",
           "preds_per_paper", "cost_usd_per_paper", "latency_s_per_paper"]


def evaluate_experiment(cfg: dict[str, Any], backend: Any, judge_model: str,
                        workers: int = 4, complete_only: bool = True) -> dict[str, Any]:
    """Judge + aggregate. `complete_only`: score a run only on papers where every
    requested condition produced predictions, so conditions are compared on equal papers."""
    registry = {e["paper_id"]: e for e in paper_registry(cfg["workspace"])}
    exp_dir = cfg["out_root"] / cfg["experiment"]
    conds = cfg.get("conditions") or CONDITIONS
    gt_cache: dict[str, list[dict[str, Any]]] = {}

    def gt_of(pid: str) -> list[dict[str, Any]]:
        if pid not in gt_cache:
            gt_cache[pid] = load_ground_truth(cfg["workspace"], registry[pid])
        return gt_cache[pid]

    jobs = []
    for mk in cfg["models"]:
        for rdir_run in sorted((exp_dir / mk).glob("run*")):
            for pdir in sorted(p for p in rdir_run.iterdir() if p.is_dir()):
                have = [c for c in conds if (pdir / c / "predictions.json").exists()]
                if complete_only and len(have) != len(conds):
                    continue
                for c in have:
                    jobs.append((mk, rdir_run.name, pdir.name, c, pdir))

    def judge_job(job: tuple) -> tuple:
        mk, run, pid, cond, pdir = job
        preds = _read(pdir / cond / "predictions.json")
        gt = gt_of(pid)
        j = judge_predictions(backend, gt, preds["errors"], judge_model,
                              pdir / cond / "judge.json")
        score = score_paper(gt, preds["errors"], j["pairs"])
        score["cost_usd"] = preds["meta"].get("cost_usd")
        score["duration_s"] = preds["meta"].get("duration_s")
        if cond == "GRAPH_PLUS_TYPE_ROUTING" and (pdir / cond / "verification_report.json").exists():
            rep = _read(pdir / cond / "verification_report.json")
            rep["evaluation_only"] = {"spot_ground_truth": gt, "judge": j["pairs"],
                                      "note": "Evaluation-only block; never shown to any "
                                              "generation prompt."}
            (pdir / cond / "verification_report.json").write_text(
                json.dumps(rep, ensure_ascii=False, indent=1), encoding="utf-8")
        return job, score

    scores: dict[tuple, dict[str, dict[str, Any]]] = defaultdict(dict)
    with ThreadPoolExecutor(max_workers=workers) as pool:
        for (mk, run, pid, cond, _), score in pool.map(judge_job, jobs):
            scores[(mk, cond, run)][pid] = score

    results: dict[str, Any] = {"experiment": cfg["experiment"], "judge_model": judge_model,
                               "conditions": conds, "models": {}, "per_paper": []}
    for mk in cfg["models"]:
        m_out: dict[str, Any] = {"model": cfg["model_ids"][mk], "conditions": {}, "graphs": {}}
        for cond in conds:
            runs = {run: aggregate_run(papers) for (m, c, run), papers in sorted(scores.items())
                    if m == mk and c == cond}
            if not runs:
                continue
            summary = {k: _mean_std([r[k] for r in runs.values()]) for k in SCALARS}
            cats: dict[str, Any] = {}
            for c in SPOT_CATEGORIES:
                vals = [r["recall_by_category"][c]["recall"] for r in runs.values()
                        if c in r["recall_by_category"]]
                if vals:
                    tot = next(r["recall_by_category"][c]["total"] for r in runs.values()
                               if c in r["recall_by_category"])
                    cats[c] = dict(_mean_std(vals), total=tot)
            conf: list[tuple[float, bool]] = []
            confusion: Counter = Counter()
            for (m, c, run), papers in scores.items():
                if m == mk and c == cond:
                    for p in papers.values():
                        conf += [tuple(x) for x in p["pred_conf"]]
                        confusion.update(f"{a} -> {b}" for a, b in p["confusion"])
            m_out["conditions"][cond] = {"runs": runs, "summary": summary,
                                         "recall_by_category": cats,
                                         "calibration_pooled": calibration(conf),
                                         "category_confusion": dict(confusion)}
        for rdir_run in sorted((exp_dir / mk).glob("run*")):
            built = [_read(p) for p in sorted(rdir_run.glob("*/graph_built.json"))]
            ver = [_read(p) for p in sorted(rdir_run.glob("*/GRAPH_PLUS_TYPE_ROUTING/graph.json"))]
            if built:
                m_out["graphs"][rdir_run.name] = graph_metrics(built, ver)
        results["models"][mk] = m_out
    for (mk, cond, run), papers in sorted(scores.items()):
        for pid, s in sorted(papers.items()):
            results["per_paper"].append({
                "model": mk, "condition": cond, "run": run, "paper_id": pid,
                "gt_categories": "; ".join(sorted(set(s["gt_categories"].values()))),
                "n_gt": s["n_gt"], "n_pred": s["n_pred"], "detected": len(s["detected"]),
                "localised": len(s["localised"]), "location_hit": len(s["location_hit"]),
                "category_correct": len(s["category_correct"]), "tp_preds": len(s["tp_preds"]),
                "cost_usd": s.get("cost_usd"), "duration_s": s.get("duration_s")})
    return results


def _fmt(ms: dict[str, Any], pct: bool = True) -> str:
    if ms["mean"] is None:
        return "—"
    if pct:
        return f"{100 * ms['mean']:.1f} ± {100 * ms['std']:.1f}"
    return f"{ms['mean']:.2f} ± {ms['std']:.2f}"


def write_results(results: dict[str, Any], out_dir: Path) -> None:
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "metrics.json").write_text(json.dumps(results, ensure_ascii=False, indent=1),
                                          encoding="utf-8")
    if results["per_paper"]:
        with open(out_dir / "per_paper.csv", "w", newline="", encoding="utf-8") as fh:
            w = csv.DictWriter(fh, fieldnames=list(results["per_paper"][0]))
            w.writeheader()
            w.writerows(results["per_paper"])
    rows = []
    L = [f"# Results — {results['experiment']}", "",
         f"Judge: `{results['judge_model']}`. Percentages are mean ± standard deviation over "
         "runs (n = number of runs scored). Precision is against SPOT annotations only: a "
         "predicted error that is real but not annotated counts as a false positive.", ""]
    for mk, m in results["models"].items():
        L += [f"## {mk} (`{m['model']}`)", "",
              "| Condition | runs | papers | Paper-level detection | Recall | Precision | "
              "Localisation acc. | Location hit | Category acc. | Preds/paper | "
              "Cost $/paper | Latency s/paper |", "|---|---|---|---|---|---|---|---|---|---|---|---|"]
        for cond, c in m["conditions"].items():
            s = c["summary"]
            n_p = next(iter(c["runs"].values()))["n_papers"]
            L.append(f"| {cond} | {s['recall']['n']} | {n_p} | {_fmt(s['paper_detection_rate'])} "
                     f"| {_fmt(s['recall'])} | {_fmt(s['precision'])} "
                     f"| {_fmt(s['localisation_accuracy'])} | {_fmt(s['location_hit_rate'])} "
                     f"| {_fmt(s['category_accuracy'])} | {_fmt(s['preds_per_paper'], False)} "
                     f"| {_fmt(s['cost_usd_per_paper'], False)} "
                     f"| {_fmt(s['latency_s_per_paper'], False)} |")
            rows.append({"model": mk, "condition": cond, "runs": s["recall"]["n"],
                         "papers": n_p,
                         **{f"{k}_{a}": s[k][a] for k in SCALARS for a in ("mean", "std")},
                         "ece": c["calibration_pooled"]["ece"],
                         "brier": c["calibration_pooled"]["brier"]})
        cats = [c for c in SPOT_CATEGORIES
                if any(c in x["recall_by_category"] for x in m["conditions"].values())]
        L += ["", "Recall by SPOT category (mean ± std over runs; n = annotated errors):", "",
              "| Condition | " + " | ".join(cats) + " |", "|---|" + "---|" * len(cats)]
        for cond, c in m["conditions"].items():
            L.append(f"| {cond} | " + " | ".join(
                f"{_fmt(c['recall_by_category'][k])} (n={c['recall_by_category'][k]['total']})"
                if k in c["recall_by_category"] else "—" for k in cats) + " |")
        L += ["", "Calibration of prediction confidence (pooled over runs):", "",
              "| Condition | predictions | ECE | Brier |", "|---|---|---|---|"]
        for cond, c in m["conditions"].items():
            cal = c["calibration_pooled"]
            L.append(f"| {cond} | {cal['n']} | {cal['ece']} | {cal['brier']} |")
        tr = m["conditions"].get("GRAPH_PLUS_TYPE_ROUTING")
        if tr:
            L += ["", f"Route accuracy on detected errors (GRAPH_PLUS_TYPE_ROUTING): "
                      f"{_fmt(tr['summary']['route_accuracy_on_detected'])}", ""]
            if tr["category_confusion"]:
                L += ["Category confusion on matched errors (annotated -> predicted), "
                      "GRAPH_PLUS_TYPE_ROUTING vs DIRECT:", ""]
                d = m["conditions"].get("DIRECT", {}).get("category_confusion", {})
                for k in sorted(set(tr["category_confusion"]) | set(d)):
                    L.append(f"- {k}: routed {tr['category_confusion'].get(k, 0)}, "
                             f"direct {d.get(k, 0)}")
        if m["graphs"]:
            keys = ["nodes_mean", "edges_mean", "schema_valid_rate", "provenance_coverage",
                    "exact_span_rate", "referential_integrity_rate",
                    "guard_violations_per_graph", "isolated_node_fraction",
                    "route_type_consistency", "not_machine_verifiable_fraction",
                    "human_review_fraction", "unsupported_edge_fraction",
                    "formalisation_attempt_rate", "lean_candidate_rate",
                    "build_cost_usd_per_paper", "build_latency_s_per_paper"]
            runs = list(m["graphs"])
            L += ["", "Graph validity and secondary metrics:", "",
                  "| Metric | " + " | ".join(runs) + " |", "|---|" + "---|" * len(runs)]
            for k in keys:
                L.append(f"| {k} | " + " | ".join(str(m["graphs"][r].get(k, "—"))
                                                  for r in runs) + " |")
        L.append("")
    L += ["## Not measured", "",
          "- **Human audit agreement** needs expert annotation of a graph sample; "
          "`arggraph audit-sample` writes the sample to annotate.",
          "- **Lean compile rate** of formal candidates is reported by `arggraph lean-check` "
          "when a Mathlib project is available.", ""]
    (out_dir / "results.md").write_text("\n".join(L), encoding="utf-8")
    if rows:
        with open(out_dir / "summary.csv", "w", newline="", encoding="utf-8") as fh:
            w = csv.DictWriter(fh, fieldnames=list(rows[0]))
            w.writeheader()
            w.writerows(rows)
    try:
        _charts(results, out_dir)
    except Exception as exc:  # noqa: BLE001 — charts are optional
        print(f"charts skipped: {exc}")


def _charts(results: dict[str, Any], out_dir: Path) -> None:
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    metrics = [("paper_detection_rate", "Paper-level detection"), ("recall", "Error recall"),
               ("precision", "Precision"), ("localisation_accuracy", "Localisation accuracy")]
    models = list(results["models"])
    conds = results["conditions"]
    palette = ["#6b7280", "#2a78d6", "#1ba672", "#d9822b"]
    fig, axes = plt.subplots(1, len(metrics), figsize=(4.2 * len(metrics), 4), sharey=True)
    for ax, (key, title) in zip(axes, metrics):
        width = 0.8 / max(1, len(conds))
        for ci, cond in enumerate(conds):
            means, stds = [], []
            for mk in models:
                s = results["models"][mk]["conditions"].get(cond, {}).get("summary", {}).get(key)
                means.append(100 * (s["mean"] or 0) if s else 0)
                stds.append(100 * (s["std"] or 0) if s else 0)
            xs = [i + ci * width for i in range(len(models))]
            ax.bar(xs, means, width * 0.92, yerr=stds, capsize=2, label=cond,
                   color=palette[ci % len(palette)], error_kw={"elinewidth": 0.8})
        ax.set_xticks([i + width * (len(conds) - 1) / 2 for i in range(len(models))])
        ax.set_xticklabels(models)
        ax.set_title(title, fontsize=11)
        ax.spines[["top", "right"]].set_visible(False)
        ax.grid(axis="y", alpha=0.25)
    axes[0].set_ylabel("% (mean ± std over runs)")
    axes[-1].legend(fontsize=8, frameon=False, loc="upper right")
    fig.tight_layout()
    fig.savefig(out_dir / "conditions.png", dpi=150)
    plt.close(fig)
