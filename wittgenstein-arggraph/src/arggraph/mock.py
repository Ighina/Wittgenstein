"""Deterministic offline responders for `MockBackend` (tests and dry runs)."""
from __future__ import annotations

import re
from typing import Any, Callable

from .schema import ROUTES_BY_PROPOSITION_TYPE, ROUTES_BY_RELATION_TYPE

_KEYWORDS = [
    ("THEORETICAL_CLAIM", r"theorem|lemma|proposition|proof|\\\(|\$"),
    ("STATISTICAL_CLAIM", r"p\s*[<=]|significan|confidence interval"),
    ("EMPIRICAL_OBSERVATION", r"\d+(\.\d+)?\s*%|figure|fig\.|table|measured|observed"),
    ("METHODOLOGICAL_CLAIM", r"we used|were treated|was performed|protocol|incubat"),
    ("ASSUMPTION", r"\bassume|suppose\b"),
    ("DEFINITION", r"\bdefine|is defined|denote\b"),
    ("CONCLUSION", r"we conclude|in conclusion|we show|demonstrate"),
]


def _propositions(v: dict[str, Any]) -> dict[str, Any]:
    text = v.get("paper_text", "")
    props = []
    for m in re.finditer(r"[A-Z][^.\n]{40,260}\.", text):
        sent = m.group(0)
        if "[[FIGURE" in sent:
            continue
        ptype = next((t for t, rx in _KEYWORDS if re.search(rx, sent, re.I)), "INTERPRETATION")
        props.append({"local_id": f"P{len(props) + 1}", "quote": sent, "statement": sent,
                      "section": "S000", "proposition_type": ptype, "modality": "ASSERTED",
                      "formalisation_candidate": None, "linked_artifacts": [],
                      "missing_context": None, "confidence": 0.6, "rationale": "mock"})
        if len(props) >= 12:
            break
    if not props:
        props.append({"local_id": "P1", "quote": text.strip()[:120] or "empty",
                      "statement": "mock", "section": "S000",
                      "proposition_type": "INTERPRETATION", "modality": "ASSERTED",
                      "confidence": 0.5, "rationale": "mock"})
    return {"propositions": props}


def _node_ids(listing: str) -> list[tuple[str, str]]:
    return re.findall(r"^(N\d+) \[([A-Z_]+)/", listing or "", re.M)


def _edges(v: dict[str, Any]) -> dict[str, Any]:
    ids = [i for i, _ in _node_ids(v.get("node_listing", ""))]
    edges = [{"source": a, "target": b, "relation_type": "SUPPORTS", "logical_role": "PREMISE",
              "justification": None, "conflicting_spans": [], "confidence": 0.6,
              "rationale": "mock chain"} for a, b in zip(ids, ids[1:])]
    if len(ids) >= 3:
        edges.append({"source": ids[0], "target": ids[2], "relation_type": "ENTAILS",
                      "logical_role": "PREMISE", "justification": "mock derivation",
                      "conflicting_spans": [], "confidence": 0.5, "rationale": "mock entailment"})
        edges.append({"source": ids[1], "target": ids[-1], "relation_type": "CONTRADICTS",
                      "logical_role": "REBUTTAL", "justification": None,
                      "conflicting_spans": ["span a", "span b"], "confidence": 0.4,
                      "rationale": "mock conflict"})
    return {"edges": edges}


def _routes(v: dict[str, Any]) -> dict[str, Any]:
    out = [{"id": nid, "verification_route": ROUTES_BY_PROPOSITION_TYPE[t][0],
            "verifiability": "VERIFIABLE_FROM_MANUSCRIPT", "required_inputs": [],
            "tool_candidates": ["llm_reasoner"], "risk_notes": [], "missing_context": None}
           for nid, t in _node_ids(v.get("node_listing", ""))]
    for eid, rel in re.findall(r"^(E\d+): N\d+ -\[([A-Z_]+)/", v.get("edge_listing", ""), re.M):
        out.append({"id": eid, "verification_route": ROUTES_BY_RELATION_TYPE[rel][0],
                    "verifiability": "VERIFIABLE_FROM_MANUSCRIPT", "required_inputs": [],
                    "tool_candidates": ["llm_reasoner"], "risk_notes": [],
                    "missing_context": None})
    return {"assignments": out}


def _verdicts(v: dict[str, Any]) -> dict[str, Any]:
    out = []
    for k, vid in enumerate(v.get("_ids", [])):
        bad = k == 0 and v.get("_route") in ("MATHEMATICAL_DEDUCTION", "NUMERICAL_CONSISTENCY",
                                             "FIGURE_TABLE_CONSISTENCY")
        out.append({"id": vid, "status": "FAILED" if bad else "VERIFIED",
                    "verdict": "INVALID" if bad else "VALID", "conditions": [],
                    "error_likelihood": 0.85 if bad else 0.05, "candidate_error": bad,
                    "error_category": "Equation / proof" if bad else None,
                    "rationale": "mock: step does not follow" if bad else "mock: checked",
                    "formalisation_attempted": bad,
                    "lean_candidate": "theorem mock_claim : (1 : Nat) + 1 = 2 := by sorry"
                    if bad else None, "needed_information": None})
    return {"verdicts": out}


def _error(node_ids: list[str], edge_ids: list[str], route: str | None = None) -> dict[str, Any]:
    return {"rank": 1, "error_category": "Equation / proof", "location": "Section 1, Eq. (1)",
            "quote": None, "description": "mock: the stated identity does not hold",
            "node_ids": node_ids, "edge_ids": edge_ids, "verification_route": route,
            "evidence": "mock evidence", "confidence": 0.7, "minimal_repair": None}


def _direct(v: dict[str, Any]) -> dict[str, Any]:
    return {"errors": [_error([], [])], "paper_verdict": "ERRORS_FOUND", "summary": "mock"}


def _graph_cond(v: dict[str, Any]) -> dict[str, Any]:
    g = v.get("_graph") or {"nodes": []}
    ids = [n["node_id"] for n in g["nodes"][:1]]
    return {"errors": [_error(ids, [])] if ids else [], "summary": "mock"}


def _diagnosis(v: dict[str, Any]) -> dict[str, Any]:
    errs = []
    for it in (v.get("_flagged") or [])[:2]:
        nid, eid = it.get("node_id"), it.get("edge_id")
        errs.append(_error([nid] if nid else [], [eid] if eid else [],
                           it.get("verification_route")))
    return {"errors": errs, "summary": "mock diagnosis"}


def _judge(v: dict[str, Any]) -> dict[str, Any]:
    if v.get("_gt") and v.get("_preds"):
        return {"pairs": [{"gt_id": v["_gt"][0]["gt_id"], "pred_index": 0, "same_error": True,
                           "location_match": True, "reason": "mock"}]}
    return {"pairs": []}


def default_responders() -> dict[str, Callable[[dict[str, Any]], Any]]:
    return {"PROPOSITION_AGENT": _propositions, "GRAPH_AGENT": _edges, "ROUTER_AGENT": _routes,
            "VERIFIER_AGENT": _verdicts, "DIRECT_AGENT": _direct,
            "GRAPH_ONLY_AGENT": _graph_cond, "GRAPH_EVIDENCE_AGENT": _graph_cond,
            "DIAGNOSIS_AGENT": _diagnosis, "JUDGE": _judge}
