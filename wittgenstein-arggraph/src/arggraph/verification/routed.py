"""Stage 5 — type-conditioned verification (VERIFIER_AGENT), one call per route batch."""
from __future__ import annotations

from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from typing import Any

from ..llm import OUTPUT_INSTRUCTIONS, AgentError, call_agent, load_prompt, render
from ..schema import (ROUTE_PROMPTS, SPOT_CATEGORIES, STATUSES, VERDICTS, VERIFICATION_ROUTES,
                      normalise_spot_category, vocab_block)
from .evidence import evidence_bundle

BATCH_SIZE = 36


def _item_listing(graph: dict[str, Any], nodes: list[dict[str, Any]],
                  edges: list[dict[str, Any]]) -> str:
    by_id = {n["node_id"]: n for n in graph["nodes"]}
    lines: list[str] = []
    for n in nodes:
        lines.append(f"NODE {n['node_id']} [{n['proposition_type']}/{n['modality']}] "
                     f"(section {n['span']['section']}: {n['span'].get('section_title') or ''})")
        lines.append(f"  quote: {n['span']['quote']}")
        if n.get("statement"):
            lines.append(f"  statement: {n['statement']}")
        if n.get("formalisation_candidate"):
            lines.append(f"  formal candidate: {n['formalisation_candidate']}")
        if n.get("linked_artifacts"):
            lines.append(f"  linked artifacts: {', '.join(n['linked_artifacts'])}")
        plan = n.get("verification_plan") or {}
        if plan.get("required_inputs"):
            lines.append(f"  required inputs: {'; '.join(plan['required_inputs'])}")
        if plan.get("risk_notes"):
            lines.append(f"  risk notes: {'; '.join(plan['risk_notes'])}")
        if n.get("missing_context"):
            lines.append(f"  missing context: {n['missing_context']}")
        for dep in n.get("dependencies", [])[:8]:
            if dep in by_id:
                d = by_id[dep]
                lines.append(f"  depends on {dep} [{d['proposition_type']}]: "
                             f"{(d.get('statement') or d['span']['quote'])[:260]}")
        lines.append("")
    for e in edges:
        s, t = by_id.get(e["source"]), by_id.get(e["target"])
        lines.append(f"EDGE {e['edge_id']}: {e['source']} -[{e['relation_type']}/"
                     f"{e['logical_role']}]-> {e['target']}")
        if s:
            lines.append(f"  source {e['source']} [{s['proposition_type']}]: {s['span']['quote']}")
        if t:
            lines.append(f"  target {e['target']} [{t['proposition_type']}]: {t['span']['quote']}")
        lines.append(f"  rationale: {e['rationale']}")
        if e.get("justification"):
            lines.append(f"  justification: {e['justification']}")
        if e.get("conflicting_spans"):
            lines.append("  conflicting spans: " + " <<>> ".join(e["conflicting_spans"][:2]))
        plan = e.get("verification_plan") or {}
        if plan.get("risk_notes"):
            lines.append(f"  risk notes: {'; '.join(plan['risk_notes'])}")
        lines.append("")
    return "\n".join(lines)


def _make_validator(ids: list[str]):
    def norm(v: Any) -> str:
        return str(v or "").strip().upper().replace(" ", "_").replace("-", "_")

    def validate(data: Any) -> list[str]:
        verdicts = data.get("verdicts") if isinstance(data, dict) else None
        if not isinstance(verdicts, list):
            return ["top-level key `verdicts` must be an array"]
        problems: list[str] = []
        seen = set()
        for v in verdicts:
            if not isinstance(v, dict):
                continue
            vid = v.get("id")
            v["status"] = norm(v.get("status"))
            v["verdict"] = norm(v.get("verdict")) or None
            if v["status"] not in STATUSES or v["status"] == "UNVERIFIED":
                problems.append(f"{vid}: invalid status {v['status']!r}")
                continue
            if v["verdict"] not in VERDICTS:
                v["verdict"] = "UNDETERMINED"
            if not str(v.get("rationale") or "").strip():
                problems.append(f"{vid}: empty rationale")
                continue
            try:
                v["error_likelihood"] = min(1.0, max(0.0, float(v.get("error_likelihood", 0.5))))
            except (TypeError, ValueError):
                v["error_likelihood"] = 0.5
            if v["status"] == "HUMAN_REVIEW_REQUIRED" \
                    and not str(v.get("needed_information") or "").strip():
                problems.append(f"{vid}: HUMAN_REVIEW_REQUIRED must state `needed_information`")
                continue
            seen.add(vid)
        missing = [i for i in ids if i not in seen]
        if len(missing) > max(1, len(ids) // 10):
            problems.append(f"{len(missing)} items have no valid verdict, e.g. {missing[:10]}")
        return problems

    return validate


def _apply_verdict(item: dict[str, Any], v: dict[str, Any], route: str, lean_ids: list[str]
                   ) -> None:
    cat = normalise_spot_category(v.get("error_category")) if v.get("error_category") else None
    candidate = bool(v.get("candidate_error")) and cat in SPOT_CATEGORIES
    lean = str(v["lean_candidate"]).strip() if v.get("lean_candidate") else None
    lean_id = None
    if lean:
        lean_ids.append(item.get("node_id") or item.get("edge_id"))
        lean_id = f"L{len(lean_ids):03d}"
    item["verification"] = {
        "verification_route": route,
        "status": v["status"],
        "verdict": v["verdict"],
        "conditions": [str(c) for c in v["conditions"]]
        if isinstance(v.get("conditions"), list)
        else ([str(v["conditions"])] if v.get("conditions") else []),
        "formalisation_attempted": bool(v.get("formalisation_attempted") or lean),
        "lean_skeleton_id": lean_id,
        "lean_candidate": lean,
        "error_likelihood": v["error_likelihood"],
        "candidate_error": candidate,
        "error_category": cat if candidate else None,
        "rationale": str(v["rationale"]).strip(),
        "needed_information": str(v["needed_information"]) if v.get("needed_information")
        else None,
    }
    item["status"] = v["status"]
    item["verdict"] = v["verdict"]
    if "node_id" in item:
        item["candidate_error"] = candidate
        item["error_category"] = cat if candidate else None
        if item["verification"]["formalisation_attempted"]:
            item["formalisation_status"] = "ATTEMPTED"
        if v["status"] == "HUMAN_REVIEW_REQUIRED" and not item.get("missing_context"):
            item["missing_context"] = item["verification"]["needed_information"]


def verify_graph(backend: Any, paper: dict[str, Any], graph: dict[str, Any], model: str,
                 ingest_dir: Path | None, trace_dir: Path | None, max_workers: int = 3
                 ) -> list[dict[str, Any]]:
    """Run every route batch; verdicts are written onto the graph in place. Returns traces."""
    vocab = vocab_block()
    batches: list[tuple[str, list[dict[str, Any]], list[dict[str, Any]]]] = []
    for route in VERIFICATION_ROUTES:
        nodes = [n for n in graph["nodes"] if n["verification_route"] == route]
        edges = [e for e in graph["edges"] if e["verification_route"] == route]
        if route == "HUMAN_REVIEW_REQUIRED":
            # No automated verifier: typed status + what a human needs (never "correct").
            for it in nodes + edges:
                need = it.get("missing_context") or "domain-expert review of the source material"
                it["status"], it["verdict"] = "HUMAN_REVIEW_REQUIRED", "UNDETERMINED"
                it["verification"] = {
                    "verification_route": route, "status": "HUMAN_REVIEW_REQUIRED",
                    "verdict": "UNDETERMINED", "conditions": [],
                    "formalisation_attempted": False, "lean_skeleton_id": None,
                    "lean_candidate": None, "error_likelihood": 0.15, "candidate_error": False,
                    "error_category": None,
                    "rationale": "Routed to human review; not assessed automatically.",
                    "needed_information": need}
            continue
        items = [("n", n) for n in nodes] + [("e", e) for e in edges]
        for start in range(0, len(items), BATCH_SIZE):
            chunk = items[start:start + BATCH_SIZE]
            batches.append((route, [x for k, x in chunk if k == "n"],
                            [x for k, x in chunk if k == "e"]))

    lean_ids: list[str] = []

    def run_batch(idx: int) -> dict[str, Any]:
        route, nodes, edges = batches[idx]
        ids = [n["node_id"] for n in nodes] + [e["edge_id"] for e in edges]
        ev_nodes = {n["node_id"] for n in nodes}
        for n in nodes:
            ev_nodes.update(n.get("dependencies", [])[:8])
        for e in edges:
            ev_nodes.update([e["source"], e["target"]])
        evidence, files = evidence_bundle(paper, graph, sorted(ev_nodes), ingest_dir)
        common = render(load_prompt("verifier_common"), dict(
            vocab, item_listing=_item_listing(graph, nodes, edges), evidence=evidence,
            output_instructions=OUTPUT_INSTRUCTIONS))
        variables = dict(vocab, paper_id=paper["paper_id"], verifier_common=common,
                         _ids=ids, _route=route)
        name = f"verifier_{route.lower()}_{idx:02d}"
        try:
            res = call_agent(backend, "VERIFIER_AGENT", ROUTE_PROMPTS[route], variables, model,
                             files=files, validator=_make_validator(ids), trace_dir=trace_dir,
                             trace_name=name)
            return {"route": route, "ids": ids, "verdicts": res.data["verdicts"],
                    "trace": res.trace}
        except AgentError as exc:
            return {"route": route, "ids": ids, "verdicts": [],
                    "trace": {"role": "VERIFIER_AGENT", "template": ROUTE_PROMPTS[route],
                              "ok": False, "error": str(exc)[:400], "duration_s": 0,
                              "cost_usd": 0, "attempts": []}}

    with ThreadPoolExecutor(max_workers=max(1, max_workers)) as pool:
        results = list(pool.map(run_batch, range(len(batches))))

    items_by_id: dict[str, dict[str, Any]] = {n["node_id"]: n for n in graph["nodes"]}
    items_by_id.update({e["edge_id"]: e for e in graph["edges"]})
    traces = []
    for res in results:
        traces.append(res["trace"])
        got = set()
        for v in res["verdicts"]:
            if isinstance(v, dict) and v.get("id") in res["ids"] \
                    and v.get("status") in STATUSES and str(v.get("rationale") or "").strip() \
                    and isinstance(v.get("error_likelihood"), float):
                _apply_verdict(items_by_id[v["id"]], v, res["route"], lean_ids)
                got.add(v["id"])
        for missing in set(res["ids"]) - got:
            # Absence of verification is never treated as proof of correctness.
            it = items_by_id[missing]
            it["status"], it["verdict"] = "UNDETERMINED", "UNDETERMINED"
            it["verification"] = {
                "verification_route": res["route"], "status": "UNDETERMINED",
                "verdict": "UNDETERMINED", "conditions": [], "formalisation_attempted": False,
                "lean_skeleton_id": None, "lean_candidate": None, "error_likelihood": 0.2,
                "candidate_error": False, "error_category": None,
                "rationale": "The verifier returned no usable verdict for this item.",
                "needed_information": "re-run verification"}
    return traces
