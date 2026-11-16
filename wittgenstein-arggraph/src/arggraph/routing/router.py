"""Stage 4 — verification-plan assignment (ROUTER_AGENT)."""
from __future__ import annotations

from pathlib import Path
from typing import Any

from ..graph.build import edge_listing, node_listing
from ..ingestion.ingest import artifact_index
from ..llm import OUTPUT_INSTRUCTIONS, AgentResult, call_agent
from ..schema import (ROUTES_BY_PROPOSITION_TYPE, ROUTES_BY_RELATION_TYPE, VERIFIABILITY,
                      VERIFICATION_ROUTES, vocab_block)


def _norm(v: Any) -> str:
    return str(v or "").strip().upper().replace(" ", "_").replace("-", "_")


def _strs(v: Any) -> list[str]:
    if isinstance(v, str):
        return [v] if v.strip() else []
    return [str(x) for x in (v or []) if str(x).strip()]


def make_validator(graph: dict[str, Any]):
    ids = [n["node_id"] for n in graph["nodes"]] + [e["edge_id"] for e in graph["edges"]]

    def validate(data: Any) -> list[str]:
        items = data.get("assignments") if isinstance(data, dict) else None
        if not isinstance(items, list):
            return ["top-level key `assignments` must be an array"]
        problems: list[str] = []
        seen = set()
        for a in items:
            if not isinstance(a, dict):
                continue
            a["verification_route"] = _norm(a.get("verification_route"))
            a["verifiability"] = _norm(a.get("verifiability"))
            if a["verification_route"] not in VERIFICATION_ROUTES:
                problems.append(f"{a.get('id')}: invalid verification_route "
                                f"{a['verification_route']!r}")
                continue
            if a["verifiability"] not in VERIFIABILITY:
                a["verifiability"] = ("NOT_MACHINE_VERIFIABLE"
                                      if a["verification_route"] == "HUMAN_REVIEW_REQUIRED"
                                      else "VERIFIABLE_FROM_MANUSCRIPT")
            if a["verification_route"] == "HUMAN_REVIEW_REQUIRED" \
                    and not str(a.get("missing_context") or "").strip():
                problems.append(f"{a.get('id')}: HUMAN_REVIEW_REQUIRED must explain in "
                                "`missing_context` what additional information is needed")
            seen.add(a.get("id"))
        missing = [i for i in ids if i not in seen]
        if len(missing) > max(1, len(ids) // 10):
            problems.append(f"{len(missing)} nodes/edges have no assignment, e.g. {missing[:10]}; "
                            "every node AND every edge needs exactly one")
        return problems

    return validate


def assign_routes(backend: Any, paper: dict[str, Any], graph: dict[str, Any], model: str,
                  trace_dir: Path | None) -> AgentResult:
    variables = dict(vocab_block(), paper_id=paper["paper_id"],
                     node_listing=node_listing(graph["nodes"]),
                     edge_listing=edge_listing(graph["edges"]),
                     artifact_index=artifact_index(paper),
                     output_instructions=OUTPUT_INSTRUCTIONS)
    return call_agent(backend, "ROUTER_AGENT", "route_assignment", variables, model,
                      validator=make_validator(graph), trace_dir=trace_dir)


def apply_routes(graph: dict[str, Any], assignments: list[dict[str, Any]]) -> list[str]:
    """Write plans onto nodes/edges. Returns ids that fell back to the type default."""
    by_id = {a.get("id"): a for a in assignments if isinstance(a, dict)
             and a.get("verification_route") in VERIFICATION_ROUTES}
    defaulted: list[str] = []
    items = ([(n, "node_id", ROUTES_BY_PROPOSITION_TYPE, "proposition_type")
              for n in graph["nodes"]]
             + [(e, "edge_id", ROUTES_BY_RELATION_TYPE, "relation_type")
                for e in graph["edges"]])
    for item, key, table, tkey in items:
        a = by_id.get(item[key])
        if a is None:
            defaulted.append(item[key])
            a = {"verification_route": table.get(item[tkey], ["DEFENSIBLE_INFERENCE"])[0],
                 "verifiability": "VERIFIABLE_FROM_MANUSCRIPT",
                 "risk_notes": ["route defaulted from type: router gave no assignment"]}
        route = a["verification_route"]
        item["verification_route"] = route
        item["verification_plan"] = {
            "verification_route": route,
            "verifiability": a.get("verifiability") or "VERIFIABLE_FROM_MANUSCRIPT",
            "required_inputs": _strs(a.get("required_inputs")),
            "expected_output": "VALID / INVALID / UNDETERMINED",
            "tool_candidates": _strs(a.get("tool_candidates")),
            "risk_notes": _strs(a.get("risk_notes")),
        }
        if a.get("missing_context"):
            item["missing_context"] = str(a["missing_context"])
        if route == "HUMAN_REVIEW_REQUIRED":
            item["status"] = "HUMAN_REVIEW_REQUIRED"
        elif item.get("modality") == "ASSUMED" or item.get("proposition_type") == "ASSUMPTION":
            item["status"] = "ASSUMED"
    return defaulted
