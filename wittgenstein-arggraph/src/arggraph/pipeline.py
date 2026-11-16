"""Pipeline orchestration: ingest -> graph -> conditions -> artefacts, with run manifests.

Layout (everything is resumable; an existing output is never recomputed):

    output/_ingest/<paper_id>/                          canonical paper + figures (shared)
    output/<experiment>/<model_key>/run<k>/<paper_id>/
        graph_built.json                                typed, routed, audited graph
        DIRECT/predictions.json
        GRAPH_ONLY/predictions.json
        GRAPH_PLUS_EVIDENCE/predictions.json
        GRAPH_PLUS_TYPE_ROUTING/{predictions.json, graph.json, graph.html, graph.lean,
                                 formal_candidates.lean, verification_report.{json,md}}
        traces/                                         one JSON per agent call
        manifest.json                                   model, prompt hashes, artifact hashes
"""
from __future__ import annotations

import copy
import hashlib
import json
import subprocess
import threading
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
from typing import Any

import yaml

from .diagnosis.diagnose import diagnose
from .diagnosis.propagate import propagate
from .evaluation.groundtruth import paper_registry
from .export.html import render_html
from .export.lean import export_candidates, export_skeleton
from .export.report import build_report, write_report
from .extraction.propositions import extract_propositions, propositions_to_nodes
from .graph.build import assemble_graph, build_edges, edges_to_schema
from .graph.validate import audit_graph
from .ingestion.ingest import ingest_paper, load_ingested
from .llm import (AGENT_TOOLS, PACKAGE_ROOT, AgentError, ClaudeCodeBackend, MockBackend,
                  UsageLimitAbort, now_iso, prompt_hashes)
from .routing.router import apply_routes, assign_routes
from .verification.conditions import (CONDITIONS, run_direct, run_graph_evidence,
                                      run_graph_only)
from .verification.routed import verify_graph

_print_lock = threading.Lock()
ROUTE_GUARDS = {"node_route", "edge_route", "route_type_mismatch", "human_review_explanation"}


def log(msg: str) -> None:
    with _print_lock:
        print(f"[{now_iso()[11:19]}] {msg}", flush=True)


def read_json(path: Path) -> Any:
    return json.loads(path.read_text(encoding="utf-8"))


def write_json(path: Path, obj: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(path.suffix + ".tmp")
    tmp.write_text(json.dumps(obj, ensure_ascii=False, indent=1), encoding="utf-8")
    tmp.replace(path)


def load_config(path: Path) -> dict[str, Any]:
    cfg = yaml.safe_load(path.read_text(encoding="utf-8"))
    models = yaml.safe_load((PACKAGE_ROOT / "configs" / "models.yaml").read_text(
        encoding="utf-8"))["models"]
    cfg["model_ids"] = {k: models[k]["model"] for k in cfg["models"]}
    cfg["workspace"] = (PACKAGE_ROOT / cfg["workspace"]).resolve()
    cfg["out_root"] = (PACKAGE_ROOT / cfg.get("out_root", "output")).resolve()
    if cfg.get("split") and (PACKAGE_ROOT / cfg["split"]).exists():
        lines = (PACKAGE_ROOT / cfg["split"]).read_text(encoding="utf-8").splitlines()
        cfg["paper_ids"] = [ln.split()[0] for ln in lines if ln.strip() and ln[0] != "#"]
    return cfg


def make_backend(name: str, concurrency: int = 4) -> Any:
    if name == "mock":
        return MockBackend()
    if name == "claude_code":
        return ClaudeCodeBackend(concurrency=concurrency)
    raise ValueError(f"unknown backend {name!r}")


def ensure_ingest(entry: dict[str, Any], out_root: Path) -> tuple[dict[str, Any], Path]:
    ingest_dir = out_root / "_ingest" / entry["paper_id"]
    if (ingest_dir / "paper.json").exists():
        return load_ingested(ingest_dir), ingest_dir
    paper = ingest_paper(entry["paper_md"], ingest_dir, entry["paper_id"],
                         dict(entry["metadata"], source_sha256=entry["sha256"]))
    return paper, ingest_dir


def _trace_cost(traces: list[dict[str, Any]]) -> dict[str, Any]:
    return {"cost_usd": round(sum(t.get("cost_usd") or 0 for t in traces), 6),
            "duration_s": round(sum(t.get("duration_s") or 0 for t in traces), 2),
            "n_calls": sum(len(t.get("attempts") or []) for t in traces),
            "failed_calls": sum(1 for t in traces if not t.get("ok", True))}


def build_graph(backend: Any, paper: dict[str, Any], model: str, ingest_dir: Path,
                rdir: Path, run_meta: dict[str, Any]) -> dict[str, Any]:
    """Stages 2-4 + audit. Returns the routed, audited, unverified graph."""
    path = rdir / "graph_built.json"
    if path.exists():
        return read_json(path)
    tdir = rdir / "traces"
    props = extract_propositions(backend, paper, model, ingest_dir, tdir)
    nodes, _ = propositions_to_nodes(props.data["propositions"], paper)
    edges_res = build_edges(backend, paper, nodes, model, tdir)
    graph = assemble_graph(paper, nodes, edges_to_schema(edges_res.data["edges"]), {})
    first = audit_graph(graph)                         # structural guards, before routing
    route_res = assign_routes(backend, paper, graph, model, tdir)
    defaulted = apply_routes(graph, route_res.data["assignments"])
    audit = audit_graph(graph)                         # full audit, after routing
    carried = [v for v in first["guard_violations"] if v["guard"] not in ROUTE_GUARDS]
    seen = {(v["guard"], v["item"]) for v in carried}
    audit["guard_violations"] = carried + [v for v in audit["guard_violations"]
                                           if (v["guard"], v["item"]) not in seen]
    audit["repairs"] = first["repairs"] + audit["repairs"]
    audit["routes_defaulted"] = defaulted
    graph["audit"] = audit
    traces = [props.trace, edges_res.trace, route_res.trace]
    graph["generator"] = dict(run_meta, pipeline_version="0.1", built_at=now_iso(),
                              **_trace_cost(traces))
    write_json(path, graph)
    return graph


def run_condition(cond: str, backend: Any, paper: dict[str, Any], graph: dict[str, Any] | None,
                  model: str, ingest_dir: Path, rdir: Path, run_meta: dict[str, Any]
                  ) -> dict[str, Any]:
    cdir = rdir / cond
    out = cdir / "predictions.json"
    if out.exists():
        return read_json(out)
    tdir = rdir / "traces" / cond
    meta = dict(run_meta, condition=cond)
    if cond == "DIRECT":
        preds, traces = run_direct(backend, paper, model, ingest_dir, tdir)
    elif cond == "GRAPH_ONLY":
        preds, traces = run_graph_only(backend, paper, graph, model, tdir)
    elif cond == "GRAPH_PLUS_EVIDENCE":
        preds, traces = run_graph_evidence(backend, paper, graph, model, ingest_dir, tdir)
    elif cond == "GRAPH_PLUS_TYPE_ROUTING":
        g = copy.deepcopy(graph)
        traces = verify_graph(backend, paper, g, model, ingest_dir, tdir)
        effects = propagate(g)
        preds, dtraces = diagnose(backend, paper, g, effects, model, ingest_dir, tdir)
        traces = traces + dtraces
        build_audit = g.get("audit", {})
        audit_graph(g, repair=False)
        g["audit"]["build_audit"] = {k: build_audit.get(k) for k in
                                     ("guard_violations", "repairs", "routes_defaulted")}
        g["propagation_effects"] = effects
        cdir.mkdir(parents=True, exist_ok=True)
        write_json(cdir / "graph.json", g)
        export_skeleton(g, cdir / "graph.lean")
        _, cands = export_candidates(g, cdir / "formal_candidates.lean")
        render_html(g, preds, paper, cdir / "graph.html",
                    subtitle=f"{model} · run {run_meta.get('run_index')}")
        write_report(build_report(paper, g, preds, traces, meta, cands), cdir)
    else:
        raise ValueError(cond)
    result = {"condition": cond, "paper_id": paper["paper_id"], "model": model,
              "run_index": run_meta.get("run_index"), "errors": preds["errors"],
              "paper_verdict": preds.get("paper_verdict"), "summary": preds.get("summary", ""),
              "meta": _trace_cost(traces)}
    write_json(out, result)
    return result


def _git_commit() -> str | None:
    try:
        return subprocess.run(["git", "rev-parse", "HEAD"], capture_output=True, text=True,
                              cwd=str(PACKAGE_ROOT), timeout=30).stdout.strip() or None
    except Exception:  # noqa: BLE001
        return None


def write_manifest(rdir: Path, run_meta: dict[str, Any], backend: Any, started: str) -> None:
    hashes = {}
    for p in sorted(rdir.rglob("*")):
        if p.is_file() and p.name != "manifest.json":
            hashes[p.relative_to(rdir).as_posix()] = hashlib.sha256(p.read_bytes()).hexdigest()
    write_json(rdir / "manifest.json", {
        **run_meta,
        "backend": backend.name,
        "backend_version": backend.version(),
        "agent_tools": AGENT_TOOLS,
        "agent_flags": "--safe-mode --restricted --strict-mcp-config --no-session-persistence",
        "seed": None,
        "seed_note": "claude -p exposes no sampling seed or temperature; repeated runs are "
                     "independent samples indexed by run_index.",
        "prompt_sha256": prompt_hashes(),
        "git_commit": _git_commit(),
        "started_at": started,
        "finished_at": now_iso(),
        "artifact_sha256": hashes,
    })


def run_paper(backend: Any, entry: dict[str, Any], model_key: str, model: str, run_index: int,
              experiment: str, out_root: Path, conditions: list[str]) -> dict[str, Any]:
    """All requested conditions for one (paper, model, run). Returns a status summary."""
    paper, ingest_dir = ensure_ingest(entry, out_root)
    rdir = out_root / experiment / model_key / f"run{run_index}" / entry["paper_id"]
    rdir.mkdir(parents=True, exist_ok=True)
    run_meta = {"experiment": experiment, "paper_id": entry["paper_id"], "model_key": model_key,
                "model": model, "run_index": run_index}
    tag = f"{entry['paper_id']} {model_key} run{run_index}"
    started = now_iso()
    status: dict[str, Any] = {}
    todo = [c for c in conditions if not (rdir / c / "predictions.json").exists()]
    if not todo:
        return {c: "cached" for c in conditions}

    def guarded(cond: str, graph: dict[str, Any] | None) -> str:
        try:
            res = run_condition(cond, backend, paper, graph, model, ingest_dir, rdir, run_meta)
            log(f"{tag} {cond}: {len(res['errors'])} errors "
                f"(${res['meta']['cost_usd']:.2f}, {res['meta']['duration_s']:.0f}s)")
            return "ok"
        except UsageLimitAbort:
            raise
        except Exception as exc:  # noqa: BLE001 — one failed condition must not stop the batch
            write_json(rdir / cond / "error.json", {"error": str(exc)[:2000], "at": now_iso()})
            log(f"{tag} {cond}: FAILED — {str(exc)[:200]}")
            return "failed"

    with ThreadPoolExecutor(max_workers=4) as pool:
        futures = {}
        if "DIRECT" in todo:
            futures[pool.submit(guarded, "DIRECT", None)] = "DIRECT"
        graph_conds = [c for c in todo if c != "DIRECT"]
        graph = None
        if graph_conds:
            try:
                graph = build_graph(backend, paper, model, ingest_dir, rdir, run_meta)
                log(f"{tag} graph: {len(graph['nodes'])} nodes, {len(graph['edges'])} edges, "
                    f"provenance {graph['audit']['provenance_coverage']:.2f}")
            except UsageLimitAbort:
                raise
            except Exception as exc:  # noqa: BLE001
                write_json(rdir / "graph_error.json", {"error": str(exc)[:2000], "at": now_iso()})
                log(f"{tag} graph: FAILED — {str(exc)[:200]}")
                for c in graph_conds:
                    status[c] = "no_graph"
        if graph is not None:
            for c in graph_conds:
                futures[pool.submit(guarded, c, graph)] = c
        for fut in as_completed(futures):
            status[futures[fut]] = fut.result()
    write_manifest(rdir, run_meta, backend, started)
    return status


def run_experiment(cfg: dict[str, Any], backend: Any, runs: list[int] | None = None,
                   models: list[str] | None = None, papers: list[str] | None = None,
                   conditions: list[str] | None = None, paper_workers: int = 3) -> None:
    registry = {e["paper_id"]: e for e in paper_registry(cfg["workspace"])}
    paper_ids = papers or cfg.get("paper_ids") or sorted(registry)
    missing = [p for p in paper_ids if p not in registry]
    if missing:
        raise SystemExit(f"papers not in workspace: {missing}")
    conds = conditions or cfg.get("conditions") or CONDITIONS
    model_keys = models or cfg["models"]
    run_ids = runs or list(range(1, int(cfg["runs"]) + 1))
    for pid in paper_ids:                              # ingest serially, once
        ensure_ingest(registry[pid], cfg["out_root"])
    # Run index is the OUTER loop: a complete replicate of every model x paper
    # finishes before the next one starts, so a partial batch is still a result.
    tasks = [(r, mk, pid) for r in run_ids for pid in paper_ids for mk in model_keys]
    log(f"experiment {cfg['experiment']}: {len(paper_ids)} papers x {len(model_keys)} models x "
        f"{len(run_ids)} runs x {len(conds)} conditions = {len(tasks)} paper-runs")
    done = 0
    with ThreadPoolExecutor(max_workers=paper_workers) as pool:
        futs = {pool.submit(run_paper, backend, registry[pid], mk, cfg["model_ids"][mk], r,
                            cfg["experiment"], cfg["out_root"], conds): (r, mk, pid)
                for r, mk, pid in tasks}
        try:
            for fut in as_completed(futs):
                r, mk, pid = futs[fut]
                done += 1
                try:
                    log(f"[{done}/{len(tasks)}] {pid} {mk} run{r}: {fut.result()}")
                except UsageLimitAbort as exc:
                    log(f"ABORT — usage limit persists: {exc}. Re-run to resume.")
                    pool.shutdown(wait=False, cancel_futures=True)
                    raise SystemExit(2) from exc
                except AgentError as exc:
                    log(f"[{done}/{len(tasks)}] {pid} {mk} run{r}: ERROR {exc}")
        except KeyboardInterrupt:
            pool.shutdown(wait=False, cancel_futures=True)
            raise
