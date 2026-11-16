"""Stage 3 — typed argument-graph construction (GRAPH_AGENT)."""
from __future__ import annotations

from pathlib import Path
from typing import Any

from ..llm import OUTPUT_INSTRUCTIONS, AgentResult, call_agent
from ..schema import (LOGICAL_ROLES, RELATION_TYPES, SCHEMA_VERSION, SUPPORT_FLOW_RELATIONS,
                      vocab_block)

MAX_EDGES = 140


def node_listing(nodes: list[dict[str, Any]], with_routes: bool = False) -> str:
    """Compact text listing of nodes for prompts."""
    lines = []
    for n in nodes:
        head = (f"{n['node_id']} [{n['proposition_type']}/{n['modality']}] "
                f"(section {n['span']['section']}: {n['span'].get('section_title') or ''})")
        if with_routes:
            head += f" route={n['verification_route']}"
        if n.get("linked_artifacts"):
            head += f" artifacts={','.join(n['linked_artifacts'])}"
        lines.append(head)
        lines.append(f"    quote: {n['span']['quote']}")
        if n.get("statement"):
            lines.append(f"    statement: {n['statement']}")
    return "\n".join(lines)


def edge_listing(edges: list[dict[str, Any]], with_routes: bool = False) -> str:
    lines = []
    for e in edges:
        s = (f"{e['edge_id']}: {e['source']} -[{e['relation_type']}/{e['logical_role']}]-> "
             f"{e['target']}")
        if with_routes:
            s += f" route={e['verification_route']}"
        s += f" — {e['rationale']}"
        if e.get("justification"):
            s += f" | justification: {e['justification']}"
        lines.append(s)
    return "\n".join(lines) or "(no edges)"


def make_validator(node_ids: set[str]):
    def norm(v: Any) -> str:
        return str(v or "").strip().upper().replace(" ", "_").replace("-", "_")

    def validate(data: Any) -> list[str]:
        edges = data.get("edges") if isinstance(data, dict) else None
        if not isinstance(edges, list):
            return ["top-level key `edges` must be an array"]
        problems: list[str] = []
        del edges[MAX_EDGES:]
        bad = 0
        for i, e in enumerate(edges):
            if not isinstance(e, dict):
                bad += 1
                problems.append(f"edges[{i}] is not an object")
                continue
            e["relation_type"] = norm(e.get("relation_type"))
            e["logical_role"] = norm(e.get("logical_role"))
            if e.get("source") not in node_ids or e.get("target") not in node_ids:
                bad += 1
                problems.append(f"edges[{i}]: unknown endpoint {e.get('source')}->{e.get('target')}")
            elif e["source"] == e["target"]:
                bad += 1
                problems.append(f"edges[{i}]: self-loop on {e['source']}")
            if e["relation_type"] not in RELATION_TYPES:
                bad += 1
                problems.append(f"edges[{i}]: invalid relation_type {e['relation_type']!r}")
            if e["logical_role"] not in LOGICAL_ROLES:
                e["logical_role"] = "PREMISE"
            if e["relation_type"] == "ENTAILS" and not str(e.get("justification") or "").strip():
                problems.append(f"edges[{i}]: ENTAILS requires a `justification` giving the "
                                "formal/logical derivation; otherwise use SUPPORTS")
            if e["relation_type"] == "CAUSES" and not str(e.get("justification") or "").strip():
                problems.append(f"edges[{i}]: CAUSES requires a `justification` quoting the "
                                "explicit causal claim or intervention in the text")
            if e["relation_type"] == "CONTRADICTS" and len(e.get("conflicting_spans") or []) < 2:
                problems.append(f"edges[{i}]: CONTRADICTS requires two `conflicting_spans` quotes")
        if len(node_ids) >= 4 and not edges:
            return ["the graph has no edges; an argument graph needs relations"]
        # Guard problems on a small minority of edges are repaired (and recorded)
        # by the audit stage rather than paying for another agent attempt.
        if bad == 0 and len(problems) <= max(2, len(edges) // 8):
            return []
        return problems

    return validate


def build_edges(backend: Any, paper: dict[str, Any], nodes: list[dict[str, Any]], model: str,
                trace_dir: Path | None) -> AgentResult:
    variables = dict(vocab_block(), paper_id=paper["paper_id"], paper_text=paper["text"],
                     node_listing=node_listing(nodes), output_instructions=OUTPUT_INSTRUCTIONS)
    return call_agent(backend, "GRAPH_AGENT", "graph_construction", variables, model,
                      validator=make_validator({n["node_id"] for n in nodes}),
                      trace_dir=trace_dir)


def edges_to_schema(raw_edges: list[dict[str, Any]]) -> list[dict[str, Any]]:
    edges: list[dict[str, Any]] = []
    for e in raw_edges:
        if not isinstance(e, dict):
            continue
        try:
            conf = min(1.0, max(0.0, float(e.get("confidence", 0.5))))
        except (TypeError, ValueError):
            conf = 0.5
        just = str(e.get("justification") or "").strip()
        edges.append({
            "edge_id": f"E{len(edges) + 1:03d}",
            "source": str(e.get("source")),
            "target": str(e.get("target")),
            "relation_type": e.get("relation_type"),
            "logical_role": e.get("logical_role"),
            "verification_route": "UNASSIGNED",
            "verification_plan": None,
            "justification": just or None,
            "conflicting_spans": [str(s) for s in (e.get("conflicting_spans") or [])],
            "missing_context": str(e["missing_context"]) if e.get("missing_context") else None,
            "status": "UNVERIFIED",
            "verdict": None,
            "verification": None,
            "confidence": conf,
            "rationale": str(e.get("rationale") or ""),
        })
    return edges


def assemble_graph(paper: dict[str, Any], nodes: list[dict[str, Any]],
                   edges: list[dict[str, Any]], generator: dict[str, Any]) -> dict[str, Any]:
    graph = {"schema_version": SCHEMA_VERSION, "paper_id": paper["paper_id"],
             "generator": generator, "nodes": nodes, "edges": edges, "audit": {}}
    refresh_dependencies(graph)
    return graph


def refresh_dependencies(graph: dict[str, Any]) -> None:
    """node.dependencies = sources of incoming support-flow edges."""
    deps: dict[str, list[str]] = {n["node_id"]: [] for n in graph["nodes"]}
    for e in graph["edges"]:
        if e["relation_type"] in SUPPORT_FLOW_RELATIONS and e["target"] in deps \
                and e["source"] in deps and e["source"] not in deps[e["target"]]:
            deps[e["target"]].append(e["source"])
    for n in graph["nodes"]:
        n["dependencies"] = deps[n["node_id"]]
