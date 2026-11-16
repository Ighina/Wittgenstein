"""AUDIT stage — schema validity, provenance, referential integrity, quality guards.

`audit_graph` enforces the plan's quality guards. Violations are RECORDED (they
feed the graph-validity metric) and, where a safe repair exists, repaired so the
downstream stages always receive a well-formed graph.
"""
from __future__ import annotations

import re
from typing import Any

from ..schema import (GRAPH_SCHEMA, RELATION_TYPES, ROUTES_BY_PROPOSITION_TYPE,
                      ROUTES_BY_RELATION_TYPE, SUPPORT_FLOW_RELATIONS, VERIFICATION_ROUTES,
                      schema_errors)
from .build import refresh_dependencies

NUMERIC_TYPES = {"EMPIRICAL_OBSERVATION", "STATISTICAL_CLAIM"}


def find_cycles(graph: dict[str, Any], limit: int = 20) -> list[list[str]]:
    """Cycles along support-flow edges (circular justification). Iterative DFS."""
    adj: dict[str, list[str]] = {n["node_id"]: [] for n in graph["nodes"]}
    for e in graph["edges"]:
        if e["relation_type"] in SUPPORT_FLOW_RELATIONS and e["source"] in adj \
                and e["target"] in adj:
            adj[e["source"]].append(e["target"])
    cycles: list[list[str]] = []
    state: dict[str, int] = {}
    for root in adj:
        if state.get(root):
            continue
        path: list[str] = [root]
        iters = [iter(adj[root])]
        state[root] = 1
        while iters and len(cycles) < limit:
            nxt = next(iters[-1], None)
            if nxt is None:
                state[path.pop()] = 2
                iters.pop()
            elif state.get(nxt, 0) == 0:
                state[nxt] = 1
                path.append(nxt)
                iters.append(iter(adj[nxt]))
            elif state[nxt] == 1:
                cycles.append(path[path.index(nxt):] + [nxt])
    return cycles


def audit_graph(graph: dict[str, Any], repair: bool = True) -> dict[str, Any]:
    """Check (and optionally repair) the graph; stores and returns the audit record."""
    violations: list[dict[str, str]] = []
    repairs: list[dict[str, str]] = []

    def flag(guard: str, item: str, detail: str) -> None:
        violations.append({"guard": guard, "item": item, "detail": detail})

    node_ids = {n["node_id"] for n in graph["nodes"]}

    # Guard: every edge has existing, distinct endpoints and a known relation.
    kept = []
    for e in graph["edges"]:
        if e["source"] not in node_ids or e["target"] not in node_ids \
                or e["source"] == e["target"] or e["relation_type"] not in RELATION_TYPES:
            flag("edge_endpoints", e["edge_id"],
                 f"{e['source']}-[{e['relation_type']}]->{e['target']}")
            if repair:
                repairs.append({"item": e["edge_id"], "action": "dropped malformed edge"})
                continue
        kept.append(e)
    graph["edges"] = kept

    for n in graph["nodes"]:
        # Guard: non-empty, located source span.
        if not n["span"]["quote"].strip():
            flag("node_span", n["node_id"], "empty quote")
        elif n["span"].get("match") == "unresolved":
            flag("node_provenance", n["node_id"], "quote not found in paper text")
        # Guard: every node has a route.
        if n["verification_route"] not in VERIFICATION_ROUTES:
            flag("node_route", n["node_id"], "no verification route")
        elif n["verification_route"] not in ROUTES_BY_PROPOSITION_TYPE[n["proposition_type"]]:
            flag("route_type_mismatch", n["node_id"],
                 f"{n['proposition_type']} routed to {n['verification_route']}")
        # Guard: numerical claims link to a table/figure/equation or a quoted result.
        if n["proposition_type"] in NUMERIC_TYPES and not n.get("linked_artifacts") \
                and not re.search(r"\d", n["span"]["quote"]):
            flag("numerical_grounding", n["node_id"],
                 "numerical claim with no linked artifact and no quoted number")
        # Guard: HUMAN_REVIEW_REQUIRED explains what is needed.
        if n["verification_route"] == "HUMAN_REVIEW_REQUIRED" and not n.get("missing_context"):
            flag("human_review_explanation", n["node_id"], "no statement of what is needed")
            if repair:
                n["missing_context"] = ("Router did not state what information is needed; "
                                        "requires domain-expert review of: "
                                        + n["span"]["quote"][:120])
                repairs.append({"item": n["node_id"], "action": "filled missing_context"})

    by_id = {n["node_id"]: n for n in graph["nodes"]}
    for e in graph["edges"]:
        if e["verification_route"] not in VERIFICATION_ROUTES:
            flag("edge_route", e["edge_id"], "no verification route")
        elif e["verification_route"] not in ROUTES_BY_RELATION_TYPE.get(e["relation_type"], []):
            flag("route_type_mismatch", e["edge_id"],
                 f"{e['relation_type']} routed to {e['verification_route']}")
        if e["relation_type"] == "ENTAILS" and not e.get("justification"):
            flag("entails_justification", e["edge_id"], "ENTAILS without derivation")
            if repair:
                e["relation_type"] = "SUPPORTS"
                repairs.append({"item": e["edge_id"], "action": "ENTAILS downgraded to SUPPORTS"})
        if e["relation_type"] == "CAUSES" and not e.get("justification"):
            flag("causes_explicit", e["edge_id"], "CAUSES without explicit causal wording")
            if repair:
                e["relation_type"] = "SUPPORTS"
                repairs.append({"item": e["edge_id"], "action": "CAUSES downgraded to SUPPORTS"})
        if e["relation_type"] == "CONTRADICTS" and len(e.get("conflicting_spans") or []) < 2:
            flag("contradiction_spans", e["edge_id"], "conflicting spans not identified")
            if repair and e["source"] in by_id and e["target"] in by_id:
                e["conflicting_spans"] = [by_id[e["source"]]["span"]["quote"],
                                          by_id[e["target"]]["span"]["quote"]]
                repairs.append({"item": e["edge_id"], "action": "spans filled from endpoints"})

    refresh_dependencies(graph)
    cycles = find_cycles(graph)
    for cyc in cycles:
        flag("support_cycle", cyc[0], " -> ".join(cyc))

    connected = {e["source"] for e in graph["edges"]} | {e["target"] for e in graph["edges"]}
    n_nodes = len(graph["nodes"])
    located = sum(1 for n in graph["nodes"] if n["span"].get("match") != "unresolved")
    exact = sum(1 for n in graph["nodes"] if n["span"].get("match") == "exact")
    graph["audit"] = {}
    schema_problems = schema_errors(graph, GRAPH_SCHEMA)
    audit = {
        "schema_valid": not schema_problems,
        "schema_errors": schema_problems,
        "n_nodes": n_nodes,
        "n_edges": len(graph["edges"]),
        "provenance_coverage": round(located / n_nodes, 4) if n_nodes else 0.0,
        "exact_span_rate": round(exact / n_nodes, 4) if n_nodes else 0.0,
        "referential_integrity": not any(v["guard"] == "edge_endpoints" for v in violations),
        "isolated_nodes": sorted(node_ids - connected),
        "support_cycles": cycles,
        "guard_violations": violations,
        "repairs": repairs,
    }
    graph["audit"] = audit
    return audit
