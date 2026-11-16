"""Stage 2 — proposition extraction (PROPOSITION_AGENT)."""
from __future__ import annotations

import re
from pathlib import Path
from typing import Any

from ..ingestion.ingest import artifact_index, locate_quote
from ..llm import OUTPUT_INSTRUCTIONS, AgentResult, call_agent
from ..schema import FORMALISATION_STATUSES, MODALITIES, PROPOSITION_TYPES, vocab_block

MAX_NODES = 60
MIN_PROVENANCE = 0.7


def _enum(value: Any, allowed: list[str], default: str | None = None) -> str | None:
    v = str(value or "").strip().upper().replace(" ", "_").replace("-", "_")
    return v if v in allowed else default


def make_validator(paper: dict[str, Any]):
    text = paper["text"]
    cache: dict = {}

    def validate(data: Any) -> list[str]:
        props = data.get("propositions") if isinstance(data, dict) else None
        if not isinstance(props, list) or not props:
            return ["top-level key `propositions` must be a non-empty array"]
        problems: list[str] = []
        del props[MAX_NODES:]
        unresolved = []
        for i, p in enumerate(props):
            if not isinstance(p, dict):
                problems.append(f"propositions[{i}] is not an object")
                continue
            pid = p.get("local_id") or f"P{i + 1}"
            p["local_id"] = str(pid)
            quote = str(p.get("quote") or "").strip()
            if not quote:
                problems.append(f"{pid}: empty `quote` (every proposition needs a source span)")
                continue
            ptype = _enum(p.get("proposition_type"), list(PROPOSITION_TYPES))
            if ptype is None:
                problems.append(f"{pid}: invalid proposition_type {p.get('proposition_type')!r}")
            p["proposition_type"] = ptype
            p["modality"] = _enum(p.get("modality"), MODALITIES, "ASSERTED")
            try:
                p["confidence"] = min(1.0, max(0.0, float(p.get("confidence", 0.5))))
            except (TypeError, ValueError):
                p["confidence"] = 0.5
            start, end, match = locate_quote(text, quote, cache)
            p["_span"] = (start, end, match)
            if match == "unresolved":
                unresolved.append(pid)
        if props and len(unresolved) / len(props) > 1 - MIN_PROVENANCE:
            problems.append(
                f"{len(unresolved)} of {len(props)} quotes are not verbatim text of the paper "
                f"(e.g. {unresolved[:8]}). `quote` must be an exact contiguous copy from the "
                "paper text; do not paraphrase, re-typeset LaTeX, or join distant sentences.")
        return problems

    return validate


def extract_propositions(backend: Any, paper: dict[str, Any], model: str,
                         ingest_dir: Path | None, trace_dir: Path | None) -> AgentResult:
    variables = dict(
        vocab_block(), paper_id=paper["paper_id"], paper_text=paper["text"],
        artifact_index=artifact_index(paper), max_nodes=str(MAX_NODES),
        output_instructions=OUTPUT_INSTRUCTIONS)
    files: dict[str, Any] = {}
    if ingest_dir is not None and (ingest_dir / "figures").exists():
        files["figures"] = ingest_dir / "figures"
    return call_agent(backend, "PROPOSITION_AGENT", "proposition_extraction", variables, model,
                      files=files, validator=make_validator(paper), trace_dir=trace_dir)


def resolve_artifacts(labels: Any, paper: dict[str, Any]) -> list[str]:
    """Keep agent-supplied artifact mentions (stable IDs or free labels), de-duplicated."""
    out: list[str] = []
    if isinstance(labels, str):
        labels = [labels]
    for lab in labels or []:
        s = str(lab).strip()[:80]
        if s and s not in out:
            out.append(s)
    return out


def propositions_to_nodes(props: list[dict[str, Any]], paper: dict[str, Any]
                          ) -> tuple[list[dict[str, Any]], dict[str, str]]:
    """Turn validated propositions into schema nodes, ordered by position in the paper."""
    sections = paper["sections"]

    def section_of(pos: int | None, fallback: str) -> tuple[str, str | None]:
        if pos is None:
            sec = next((s for s in sections if s["section_id"] == fallback), None)
            return (fallback or "UNKNOWN", sec["title"] if sec else None)
        cur = sections[0]
        for sec in sections:
            if sec["start_char"] <= pos:
                cur = sec
        return cur["section_id"], cur["title"]

    cache: dict = {}
    ordered = []
    for p in props:
        span = p.pop("_span", None) or locate_quote(paper["text"], p["quote"], cache)
        ordered.append((span[0] if span[0] is not None else 10 ** 12, p, span))
    ordered.sort(key=lambda t: t[0])
    nodes: list[dict[str, Any]] = []
    id_map: dict[str, str] = {}
    for i, (_, p, (start, end, match)) in enumerate(ordered, 1):
        nid = f"N{i:03d}"
        id_map[p["local_id"]] = nid
        sec_id, sec_title = section_of(start, str(p.get("section") or ""))
        cand = p.get("formalisation_candidate")
        linked = resolve_artifacts(p.get("linked_artifacts"), paper)
        if start is not None:  # add artifacts referenced or contained right at the span
            for xr in paper["cross_references"]:
                if xr["target"] and start - 5 <= xr["start_char"] <= end + 5 \
                        and xr["target"] not in linked \
                        and not re.match(r"S\d", xr["target"]):
                    linked.append(xr["target"])
            for eq in paper["equations"]:
                if eq["start_char"] < end and eq["end_char"] > start \
                        and eq["equation_id"] not in linked:
                    linked.append(eq["equation_id"])
        fstatus = _enum(p.get("formalisation_status"), FORMALISATION_STATUSES)
        nodes.append({
            "node_id": nid,
            "paper_id": paper["paper_id"],
            "span": {"section": sec_id, "section_title": sec_title, "start_char": start,
                     "end_char": end, "quote": p["quote"].strip(), "match": match},
            "statement": str(p.get("statement") or "").strip(),
            "proposition_type": p["proposition_type"],
            "modality": p["modality"],
            "formalisation_status": fstatus or ("CANDIDATE" if cand else "NOT_FORMALISED"),
            "formalisation_candidate": str(cand) if cand else None,
            "verification_route": "UNASSIGNED",
            "verification_plan": None,
            "dependencies": [],
            "linked_artifacts": linked,
            "missing_context": str(p["missing_context"]) if p.get("missing_context") else None,
            "status": "UNVERIFIED",
            "verdict": None,
            "verification": None,
            "propagation": [],
            "candidate_error": False,
            "error_category": None,
            "confidence": p["confidence"],
            "rationale": str(p.get("rationale") or ""),
        })
    return nodes, id_map
