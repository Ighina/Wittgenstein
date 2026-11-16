"""Stage 6a — deterministic verdict propagation through the graph."""
from __future__ import annotations

from typing import Any

from ..schema import FAILING_STATUSES, SUPPORT_FLOW_RELATIONS

MAX_DEPTH = 3
LIKELIHOOD_FAIL = 0.5
MATH_ROUTES = {"MATHEMATICAL_DEDUCTION"}
EMPIRICAL_ROUTES = {"NUMERICAL_CONSISTENCY", "FIGURE_TABLE_CONSISTENCY", "STATISTICAL_AUDIT"}


def is_failing(item: dict[str, Any]) -> bool:
    ver = item.get("verification") or {}
    return item.get("status") in FAILING_STATUSES \
        or float(ver.get("error_likelihood") or 0) >= LIKELIHOOD_FAIL


def propagate(graph: dict[str, Any]) -> list[dict[str, Any]]:
    """Annotate nodes with the downstream effects of failing nodes and edges.

    Direct verdicts are never overwritten; a sound-looking node downstream of a
    failure becomes CONDITIONAL. Returns the flat list of effects.
    """
    nodes = {n["node_id"]: n for n in graph["nodes"]}
    for n in nodes.values():
        n["propagation"] = []
    out_edges: dict[str, list[dict[str, Any]]] = {nid: [] for nid in nodes}
    for e in graph["edges"]:
        if e["relation_type"] in SUPPORT_FLOW_RELATIONS and e["source"] in nodes \
                and e["target"] in nodes:
            out_edges[e["source"]].append(e)
    effects: list[dict[str, Any]] = []

    def record(target: str, origin: str, via: str | None, effect: str, depth: int) -> bool:
        node = nodes[target]
        if any(p["origin"] == origin and p["effect"] == effect for p in node["propagation"]):
            return False
        entry = {"origin": origin, "via_edge": via, "effect": effect, "depth": depth}
        node["propagation"].append(entry)
        effects.append(dict(entry, target=target))
        if node.get("status") in ("VERIFIED", "UNVERIFIED", "ASSUMED"):
            node["status"] = "CONDITIONAL"
        return True

    def spread(origin: str, start: str, effect: str, depth0: int = 1) -> None:
        frontier, seen = [(start, depth0)], {start, origin}
        while frontier:
            cur, depth = frontier.pop(0)
            if depth > MAX_DEPTH:
                continue
            for e in out_edges.get(cur, []):
                tgt = e["target"]
                if tgt in seen:
                    continue
                seen.add(tgt)
                if record(tgt, origin, e["edge_id"], effect, depth):
                    frontier.append((tgt, depth + 1))

    # 1. Failing nodes weaken what rests on them.
    for nid, n in nodes.items():
        if not is_failing(n):
            continue
        route = n.get("verification_route")
        if route in MATH_ROUTES:
            effect = "CONDITIONAL_ON_FAILED_PREMISE"   # dependent theorems conditional/unsupported
        elif route in EMPIRICAL_ROUTES:
            effect = "SUSPECT_EMPIRICAL_BASIS"         # dependent empirical claims suspect
        elif route == "EXPERIMENTAL_PROTOCOL_AUDIT":
            effect = "METHODOLOGICALLY_UNDERMINED"
        else:
            effect = "WEAKENED_SUPPORT"
        spread(nid, nid, effect)

    # 2. Failing edges: the inferential link itself does not hold.
    for e in graph["edges"]:
        if e["source"] not in nodes or e["target"] not in nodes or not is_failing(e):
            continue
        rel, eid = e["relation_type"], e["edge_id"]
        if rel == "CONTRADICTS":
            # Reconciliation was attempted by the verifier and failed.
            for end in (e["source"], e["target"]):
                record(end, eid, eid, "UNRESOLVED_CONTRADICTION", 0)
                if nodes[end].get("status") not in FAILING_STATUSES:
                    nodes[end]["status"] = "CONTRADICTED"
        elif rel == "UNDERCUTS":
            record(e["target"], eid, eid, "UNDERCUT", 0)
            spread(eid, e["target"], "WEAKENED_BY_UNDERCUT")
        elif rel == "GENERALISES":
            # Flagged separately from a false local observation.
            record(e["target"], eid, eid, "UNSUPPORTED_GENERALISATION", 0)
        elif rel == "CAUSES":
            record(e["target"], eid, eid, "UNSUPPORTED_CAUSAL_LINK", 0)
            spread(eid, e["target"], "WEAKENED_SUPPORT")
        else:
            record(e["target"], eid, eid, "UNSUPPORTED_INFERENCE", 0)
            spread(eid, e["target"], "WEAKENED_SUPPORT")
    return effects
