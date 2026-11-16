"""Command line: `python -m arggraph <command>` (see README)."""
from __future__ import annotations

import argparse
import csv
import json
import random
import sys
from pathlib import Path

from .evaluation.groundtruth import paper_registry, stratified_split
from .evaluation.metrics import evaluate_experiment, write_results
from .export.html import render_html
from .export.lean import lean_check
from .llm import PACKAGE_ROOT
from .pipeline import (ensure_ingest, load_config, log, make_backend, read_json, run_experiment,
                       write_json)
from .verification.conditions import CONDITIONS

DEFAULT_CONFIG = PACKAGE_ROOT / "configs" / "experiment.yaml"


def _csv(v: str | None) -> list[str] | None:
    return [x.strip() for x in v.split(",") if x.strip()] if v else None


def cmd_split(args: argparse.Namespace) -> None:
    cfg = load_config(Path(args.config))
    split = stratified_split(cfg["workspace"], args.dev_size, args.seed)
    out = PACKAGE_ROOT / "configs" / "splits"
    out.mkdir(parents=True, exist_ok=True)
    head = (f"# Stratified by SPOT error category, seed {split['seed']}. Paper IDs only: "
            "categories and annotations are never written here.\n")
    (out / "spot_dev.txt").write_text(head + "\n".join(split["dev"]) + "\n", encoding="utf-8")
    (out / "spot_test.txt").write_text(head + "\n".join(split["test"]) + "\n", encoding="utf-8")
    print(f"dev: {len(split['dev'])} papers, test: {len(split['test'])} papers")
    for cat, c in split["category_counts"].items():
        print(f"  {cat}: {c['dev']} dev / {c['total'] - c['dev']} test")


def cmd_ingest(args: argparse.Namespace) -> None:
    cfg = load_config(Path(args.config))
    wanted = _csv(args.papers)
    for entry in paper_registry(cfg["workspace"]):
        if wanted and entry["paper_id"] not in wanted:
            continue
        paper, _ = ensure_ingest(entry, cfg["out_root"])
        print(f"{paper['paper_id']}: {paper['n_chars']} chars, {len(paper['sections'])} sections, "
              f"{len(paper['equations'])} equations, {len(paper['figures'])} figures, "
              f"{len(paper['tables'])} tables")


def cmd_run(args: argparse.Namespace) -> None:
    cfg = load_config(Path(args.config))
    if args.experiment:
        cfg["experiment"] = args.experiment
    backend = make_backend(args.backend, args.concurrency)
    conds = _csv(args.conditions)
    if conds and set(conds) - set(CONDITIONS):
        sys.exit(f"unknown conditions: {set(conds) - set(CONDITIONS)}")
    run_experiment(cfg, backend, runs=[int(r) for r in _csv(args.runs)] if args.runs else None,
                   models=_csv(args.models), papers=_csv(args.papers), conditions=conds,
                   paper_workers=args.paper_workers)


def cmd_evaluate(args: argparse.Namespace) -> None:
    cfg = load_config(Path(args.config))
    if args.experiment:
        cfg["experiment"] = args.experiment
    backend = make_backend(args.backend, args.concurrency)
    results = evaluate_experiment(cfg, backend, args.judge_model or cfg["judge_model"],
                                  workers=args.concurrency, complete_only=not args.include_partial)
    out = PACKAGE_ROOT / "results" / cfg["experiment"]
    write_results(results, out)
    print((out / "results.md").read_text(encoding="utf-8"))


def cmd_render(args: argparse.Namespace) -> None:
    cdir = Path(args.condition_dir)
    graph = read_json(cdir / "graph.json")
    preds = read_json(cdir / "predictions.json")
    print(render_html(graph, preds, None, cdir / "graph.html", local_assets=args.local_assets))


def cmd_lean_check(args: argparse.Namespace) -> None:
    cfg = load_config(Path(args.config))
    if args.experiment:
        cfg["experiment"] = args.experiment
    project = Path(args.project).resolve() if args.project else None
    rows = []
    for f in sorted((cfg["out_root"] / cfg["experiment"]).glob("*/run*/*/GRAPH_PLUS_TYPE_ROUTING")):
        skel = lean_check(f / "graph.lean")
        row = {"dir": f.as_posix(), "skeleton_ok": skel.get("ok")}
        report = read_json(f / "verification_report.json")
        cands = report.get("formal_candidates") or []
        if project and cands:
            res = lean_check(f / "formal_candidates.lean", project)
            bad = sum(1 for c in cands if any(c["line_start"] <= ln <= c["line_end"]
                                              for ln in res.get("error_lines", [])))
            row.update(candidates=len(cands), candidates_compiling=len(cands) - bad)
        else:
            row.update(candidates=len(cands), candidates_compiling=None)
        rows.append(row)
        log(str(row))
    write_json(PACKAGE_ROOT / "results" / cfg["experiment"] / "lean_check.json", rows)
    ok = [r for r in rows if r["skeleton_ok"]]
    print(f"graph.lean compiling: {len(ok)}/{len(rows)}")
    c = [r for r in rows if r["candidates_compiling"] is not None]
    if c:
        print(f"formal candidates compiling: {sum(r['candidates_compiling'] for r in c)}/"
              f"{sum(r['candidates'] for r in c)}")


def cmd_audit_sample(args: argparse.Namespace) -> None:
    """Stratified sample of graph judgments for human audit (agreement is measured offline)."""
    cfg = load_config(Path(args.config))
    if args.experiment:
        cfg["experiment"] = args.experiment
    rng = random.Random(args.seed)
    rows = []
    for g_path in sorted((cfg["out_root"] / cfg["experiment"]).glob(
            "*/run1/*/GRAPH_PLUS_TYPE_ROUTING/graph.json")):
        g = read_json(g_path)
        by_id = {n["node_id"]: n for n in g["nodes"]}
        nodes = rng.sample(g["nodes"], min(args.per_paper, len(g["nodes"])))
        edges = rng.sample(g["edges"], min(args.per_paper, len(g["edges"])))
        for n in nodes:
            rows.append({"graph": g_path.as_posix(), "item": n["node_id"], "kind": "node",
                         "text": n["span"]["quote"], "type": n["proposition_type"],
                         "route": n["verification_route"], "status": n["status"],
                         "rationale": (n.get("verification") or {}).get("rationale", "")})
        for e in edges:
            rows.append({"graph": g_path.as_posix(), "item": e["edge_id"], "kind": "edge",
                         "text": f"{by_id[e['source']]['span']['quote']} => "
                                 f"{by_id[e['target']]['span']['quote']}",
                         "type": e["relation_type"], "route": e["verification_route"],
                         "status": e["status"],
                         "rationale": (e.get("verification") or {}).get("rationale", "")})
    for r in rows:
        r.update(human_type_ok="", human_route_ok="", human_status_ok="", human_notes="")
    out = PACKAGE_ROOT / "results" / cfg["experiment"] / "audit_sample.csv"
    out.parent.mkdir(parents=True, exist_ok=True)
    with open(out, "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0]) if rows else ["graph"])
        w.writeheader()
        w.writerows(rows)
    print(f"{len(rows)} items -> {out}")


def main(argv: list[str] | None = None) -> None:
    ap = argparse.ArgumentParser(prog="arggraph", description=__doc__)
    ap.add_argument("--config", default=str(DEFAULT_CONFIG))
    sub = ap.add_subparsers(dest="cmd", required=True)

    p = sub.add_parser("split", help="write the stratified dev/test split")
    p.add_argument("--dev-size", type=int, default=18)
    p.add_argument("--seed", type=int, default=20261116)
    p.set_defaults(fn=cmd_split)

    p = sub.add_parser("ingest", help="ingest papers into the canonical representation")
    p.add_argument("--papers")
    p.set_defaults(fn=cmd_ingest)

    p = sub.add_parser("run", help="run conditions (resumable)")
    p.add_argument("--experiment")
    p.add_argument("--backend", default="claude_code", choices=["claude_code", "mock"])
    p.add_argument("--models", help="comma-separated model keys from configs/models.yaml")
    p.add_argument("--runs", help="comma-separated run indices, e.g. 1,2,3")
    p.add_argument("--papers", help="comma-separated paper ids (default: the config split)")
    p.add_argument("--conditions", help=f"comma-separated subset of {CONDITIONS}")
    p.add_argument("--concurrency", type=int, default=4, help="concurrent agent sessions")
    p.add_argument("--paper-workers", type=int, default=3)
    p.set_defaults(fn=cmd_run)

    p = sub.add_parser("evaluate", help="judge predictions against SPOT and aggregate metrics")
    p.add_argument("--experiment")
    p.add_argument("--backend", default="claude_code", choices=["claude_code", "mock"])
    p.add_argument("--judge-model")
    p.add_argument("--concurrency", type=int, default=4)
    p.add_argument("--include-partial", action="store_true",
                   help="also score papers where some conditions are missing")
    p.set_defaults(fn=cmd_evaluate)

    p = sub.add_parser("render", help="re-render graph.html for one condition directory")
    p.add_argument("condition_dir")
    p.add_argument("--local-assets", action="store_true")
    p.set_defaults(fn=cmd_render)

    p = sub.add_parser("lean-check", help="compile graph.lean (and candidates, with --project)")
    p.add_argument("--experiment")
    p.add_argument("--project", help="lake project with Mathlib for formal_candidates.lean")
    p.set_defaults(fn=cmd_lean_check)

    p = sub.add_parser("audit-sample", help="write a sample of graph judgments for human audit")
    p.add_argument("--experiment")
    p.add_argument("--per-paper", type=int, default=5)
    p.add_argument("--seed", type=int, default=7)
    p.set_defaults(fn=cmd_audit_sample)

    args = ap.parse_args(argv)
    args.fn(args)


if __name__ == "__main__":
    main()
