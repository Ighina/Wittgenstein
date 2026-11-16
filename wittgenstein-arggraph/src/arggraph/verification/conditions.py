"""The single-call conditions: DIRECT, GRAPH_ONLY, GRAPH_PLUS_EVIDENCE.

All conditions (including the routed one) emit the same prediction schema, see
`normalise_predictions`.
"""
from __future__ import annotations

from pathlib import Path
from typing import Any

from ..graph.build import edge_listing, node_listing
from ..ingestion.ingest import artifact_index
from ..llm import OUTPUT_INSTRUCTIONS, call_agent, load_prompt, render
from ..schema import (PREDICTIONS_SCHEMA, SPOT_CATEGORIES, VERIFICATION_ROUTES,
                      normalise_spot_category, schema_errors, vocab_block)
from .evidence import evidence_bundle

MAX_ERRORS = 6
CONDITIONS = ["DIRECT", "GRAPH_ONLY", "GRAPH_PLUS_EVIDENCE", "GRAPH_PLUS_TYPE_ROUTING"]


def common_vars() -> dict[str, Any]:
    vocab = vocab_block()
    return dict(vocab, task_definition=load_prompt("task_definition"),
                prediction_schema=render(load_prompt("prediction_schema"), vocab),
                output_instructions=OUTPUT_INSTRUCTIONS)


def _strs(v: Any) -> list[str]:
    if isinstance(v, str):
        return [v] if v.strip() else []
    return [str(x) for x in (v or [])]


def normalise_predictions(data: Any, graph: dict[str, Any] | None) -> list[str]:
    """Validate + normalise a predictions object in place. Returns problems."""
    if not isinstance(data, dict) or not isinstance(data.get("errors"), list):
        return ["top-level key `errors` must be an array"]
    node_ids = {n["node_id"] for n in graph["nodes"]} if graph else set()
    edge_ids = {e["edge_id"] for e in graph["edges"]} if graph else set()
    problems: list[str] = []
    cleaned = []
    for i, err in enumerate(data["errors"]):
        if not isinstance(err, dict):
            continue
        cat = normalise_spot_category(str(err.get("error_category") or ""))
        if cat not in SPOT_CATEGORIES:
            problems.append(f"errors[{i}]: error_category must be one of {SPOT_CATEGORIES}")
            continue
        try:
            conf = min(1.0, max(0.0, float(err.get("confidence", 0.5))))
        except (TypeError, ValueError):
            conf = 0.5
        route = str(err.get("verification_route") or "").strip().upper()
        item = {
            "error_category": cat,
            "location": str(err.get("location") or "").strip(),
            "quote": str(err["quote"]) if err.get("quote") else None,
            "description": str(err.get("description") or "").strip(),
            "node_ids": [x for x in _strs(err.get("node_ids")) if x in node_ids],
            "edge_ids": [x for x in _strs(err.get("edge_ids")) if x in edge_ids],
            "verification_route": route if route in VERIFICATION_ROUTES else None,
            "evidence": str(err["evidence"]) if err.get("evidence") else None,
            "confidence": conf,
            "minimal_repair": str(err["minimal_repair"]) if err.get("minimal_repair") else None,
        }
        if not item["location"] or not item["description"]:
            problems.append(f"errors[{i}]: `location` and `description` are required")
            continue
        # Quality guard: with a graph, an error must identify a node or an edge.
        if graph is not None and not item["node_ids"] and not item["edge_ids"]:
            problems.append(f"errors[{i}]: must name at least one existing graph node or edge "
                            "in node_ids / edge_ids")
            continue
        cleaned.append(item)
    cleaned.sort(key=lambda e: -e["confidence"])
    cleaned = cleaned[:MAX_ERRORS]
    for rank, item in enumerate(cleaned, 1):
        item["rank"] = rank
    data["errors"] = cleaned
    data["paper_verdict"] = "ERRORS_FOUND" if cleaned else "NO_ERRORS_FOUND"
    data["summary"] = str(data.get("summary") or "")
    if not problems:
        problems = schema_errors(data, PREDICTIONS_SCHEMA)
    return problems


def strip_graph(graph: dict[str, Any]) -> dict[str, Any]:
    """The typed graph without routing/verification state (GRAPH_ONLY / GRAPH_PLUS_EVIDENCE)."""
    return {"nodes": graph["nodes"], "edges": graph["edges"]}


def run_direct(backend: Any, paper: dict[str, Any], model: str, ingest_dir: Path | None,
               trace_dir: Path | None) -> tuple[dict[str, Any], list[dict[str, Any]]]:
    variables = dict(common_vars(), paper_id=paper["paper_id"], paper_text=paper["text"],
                     artifact_index=artifact_index(paper), _paper=paper)
    files: dict[str, Any] = {}
    if ingest_dir is not None and (ingest_dir / "figures").exists():
        files["figures"] = ingest_dir / "figures"
    res = call_agent(backend, "DIRECT_AGENT", "direct_detection", variables, model, files=files,
                     validator=lambda d: normalise_predictions(d, None), trace_dir=trace_dir)
    return res.data, [res.trace]


def run_graph_only(backend: Any, paper: dict[str, Any], graph: dict[str, Any], model: str,
                   trace_dir: Path | None) -> tuple[dict[str, Any], list[dict[str, Any]]]:
    variables = dict(common_vars(), paper_id=paper["paper_id"],
                     node_listing=node_listing(graph["nodes"]),
                     edge_listing=edge_listing(graph["edges"]), _graph=graph)
    res = call_agent(backend, "GRAPH_ONLY_AGENT", "graph_only_verification", variables, model,
                     validator=lambda d: normalise_predictions(d, graph), trace_dir=trace_dir)
    return res.data, [res.trace]


def run_graph_evidence(backend: Any, paper: dict[str, Any], graph: dict[str, Any], model: str,
                       ingest_dir: Path | None, trace_dir: Path | None
                       ) -> tuple[dict[str, Any], list[dict[str, Any]]]:
    evidence, files = evidence_bundle(paper, graph, None, ingest_dir)
    variables = dict(common_vars(), paper_id=paper["paper_id"],
                     node_listing=node_listing(graph["nodes"]),
                     edge_listing=edge_listing(graph["edges"]), evidence=evidence, _graph=graph)
    res = call_agent(backend, "GRAPH_EVIDENCE_AGENT", "graph_evidence_verification", variables,
                     model, files=files, validator=lambda d: normalise_predictions(d, graph),
                     trace_dir=trace_dir)
    return res.data, [res.trace]
