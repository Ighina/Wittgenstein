"""Stage 6b — error diagnosis (DIAGNOSIS_AGENT): flagged verdicts -> ranked error list."""
from __future__ import annotations

from pathlib import Path
from typing import Any

from ..graph.build import edge_listing
from ..llm import call_agent
from ..schema import FAILING_STATUSES
from ..verification.conditions import common_vars, normalise_predictions
from ..verification.evidence import evidence_bundle

FLAG_LIKELIHOOD = 0.3
MAX_FLAGGED = 40


def flagged_items(graph: dict[str, Any]) -> list[dict[str, Any]]:
    out = []
    for it in graph["nodes"] + graph["edges"]:
        ver = it.get("verification") or {}
        like = float(ver.get("error_likelihood") or 0)
        contradiction = any(p["effect"] == "UNRESOLVED_CONTRADICTION"
                            for p in it.get("propagation") or [])
        if it.get("status") in FAILING_STATUSES or like >= FLAG_LIKELIHOOD \
                or ver.get("candidate_error") or contradiction:
            out.append(it)
    out.sort(key=lambda it: -float((it.get("verification") or {}).get("error_likelihood") or 0))
    return out[:MAX_FLAGGED]


def _flagged_listing(graph: dict[str, Any], items: list[dict[str, Any]]) -> str:
    by_id = {n["node_id"]: n for n in graph["nodes"]}
    lines = []
    for it in items:
        ver = it.get("verification") or {}
        if "node_id" in it:
            lines.append(f"NODE {it['node_id']} [{it['proposition_type']}] (section "
                         f"{it['span']['section']}: {it['span'].get('section_title') or ''})")
            lines.append(f"  quote: {it['span']['quote']}")
            if it.get("statement"):
                lines.append(f"  statement: {it['statement']}")
        else:
            lines.append(f"EDGE {it['edge_id']}: {it['source']} -[{it['relation_type']}]-> "
                         f"{it['target']}")
            for end in ("source", "target"):
                n = by_id.get(it[end])
                if n:
                    lines.append(f"  {end} {it[end]}: {n['span']['quote'][:300]}")
        lines.append(f"  route: {it['verification_route']} | status: {it.get('status')} | "
                     f"verdict: {it.get('verdict')} | error_likelihood: "
                     f"{ver.get('error_likelihood')} | verifier category: "
                     f"{ver.get('error_category')}")
        lines.append(f"  verifier rationale: {ver.get('rationale')}")
        if ver.get("conditions"):
            lines.append(f"  conditions: {'; '.join(ver['conditions'])}")
        lines.append("")
    return "\n".join(lines)


def diagnose(backend: Any, paper: dict[str, Any], graph: dict[str, Any],
             effects: list[dict[str, Any]], model: str, ingest_dir: Path | None,
             trace_dir: Path | None) -> tuple[dict[str, Any], list[dict[str, Any]]]:
    items = flagged_items(graph)
    if not items:
        return ({"errors": [], "paper_verdict": "NO_ERRORS_FOUND",
                 "summary": "No node or edge was flagged by the type-conditioned verifiers. "
                            "This is not a proof of correctness."}, [])
    node_ids: set[str] = set()
    for it in items:
        if "node_id" in it:
            node_ids.add(it["node_id"])
            node_ids.update(it.get("dependencies", [])[:6])
        else:
            node_ids.update([it["source"], it["target"]])
    neighbourhood = [e for e in graph["edges"]
                     if e["source"] in node_ids or e["target"] in node_ids][:120]
    evidence, files = evidence_bundle(paper, graph, sorted(node_ids), ingest_dir)
    prop_lines = [f"{e['target']}: {e['effect']} (origin {e['origin']}"
                  f"{', via ' + e['via_edge'] if e.get('via_edge') else ''}, depth {e['depth']})"
                  for e in effects[:150]]
    variables = dict(common_vars(), paper_id=paper["paper_id"],
                     flagged_listing=_flagged_listing(graph, items),
                     propagation_listing="\n".join(prop_lines) or "(none)",
                     neighbourhood_listing=edge_listing(neighbourhood, with_routes=True),
                     evidence=evidence, _graph=graph, _flagged=items)
    res = call_agent(backend, "DIAGNOSIS_AGENT", "diagnosis", variables, model, files=files,
                     validator=lambda d: normalise_predictions(d, graph), trace_dir=trace_dir)
    by_id = {n["node_id"]: n for n in graph["nodes"]}
    by_id.update({e["edge_id"]: e for e in graph["edges"]})
    for err in res.data["errors"]:
        if not err.get("verification_route"):
            ref = (err["node_ids"] + err["edge_ids"])[0]
            err["verification_route"] = by_id[ref]["verification_route"]
        for nid in err["node_ids"]:
            by_id[nid]["candidate_error"] = True
            by_id[nid]["error_category"] = err["error_category"]
    return res.data, [res.trace]
