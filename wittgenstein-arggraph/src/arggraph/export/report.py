"""Verification report (JSON + Markdown) for one paper."""
from __future__ import annotations

import json
from collections import Counter
from pathlib import Path
from typing import Any

from ..schema import FAILING_STATUSES


def graph_statistics(graph: dict[str, Any]) -> dict[str, Any]:
    nodes, edges = graph["nodes"], graph["edges"]
    items = nodes + edges
    math_nodes = [n for n in nodes if n["verification_route"] == "MATHEMATICAL_DEDUCTION"]
    attempted = [n for n in math_nodes
                 if (n.get("verification") or {}).get("formalisation_attempted")]
    return {
        "n_nodes": len(nodes),
        "n_edges": len(edges),
        "proposition_types": dict(Counter(n["proposition_type"] for n in nodes)),
        "relation_types": dict(Counter(e["relation_type"] for e in edges)),
        "route_distribution": dict(Counter(i["verification_route"] for i in items)),
        "node_status": dict(Counter(n["status"] for n in nodes)),
        "edge_status": dict(Counter(e["status"] for e in edges)),
        "verifiability": dict(Counter((i.get("verification_plan") or {}).get("verifiability")
                                      or "UNASSIGNED" for i in items)),
        "failing_nodes": sum(1 for n in nodes if n["status"] in FAILING_STATUSES),
        "failing_edges": sum(1 for e in edges if e["status"] in FAILING_STATUSES),
        "human_review_items": sum(1 for i in items if i["status"] == "HUMAN_REVIEW_REQUIRED"),
        "math_nodes": len(math_nodes),
        "formalisation_attempted": len(attempted),
    }


def build_report(paper: dict[str, Any], graph: dict[str, Any], predictions: dict[str, Any],
                 traces: list[dict[str, Any]], run_meta: dict[str, Any],
                 lean_candidates: list[dict[str, Any]]) -> dict[str, Any]:
    return {
        "report_version": "0.1",
        "paper": {"paper_id": paper["paper_id"], "metadata": paper.get("metadata", {}),
                  "n_chars": paper.get("n_chars"), "n_figures": len(paper.get("figures", [])),
                  "n_tables": len(paper.get("tables", [])),
                  "n_equations": len(paper.get("equations", []))},
        "run": run_meta,
        "graph": graph,
        "graph_statistics": graph_statistics(graph),
        "error_predictions": predictions.get("errors", []),
        "paper_verdict": predictions.get("paper_verdict"),
        "summary": predictions.get("summary", ""),
        "formal_candidates": [{k: c.get(k) for k in ("item_id", "skeleton_id", "line_start",
                                                     "line_end")} for c in lean_candidates],
        "tool_traces": [{k: t.get(k) for k in ("role", "template", "template_sha256",
                                               "prompt_sha256", "model", "started_at",
                                               "finished_at", "duration_s", "cost_usd", "ok",
                                               "error")}
                        | {"attempts": len(t.get("attempts") or [])} for t in traces],
        # Filled in ONLY by the evaluation step; never visible to any generation prompt.
        "evaluation_only": {"spot_ground_truth": None, "judge": None,
                            "note": "Populated by `arggraph evaluate`. Model outputs above were "
                                    "produced without access to this block."},
    }


def render_markdown(report: dict[str, Any]) -> str:
    g, st = report["graph"], report["graph_statistics"]
    title = report["paper"]["metadata"].get("title") or report["paper"]["paper_id"]
    L = [f"# Verification report — {report['paper']['paper_id']}", "", f"**{title}**", "",
         f"Model: `{report['run'].get('model')}` · condition: `{report['run'].get('condition')}` "
         f"· run {report['run'].get('run_index')}", "",
         "## Executive error summary", "",
         report.get("summary") or "_No summary produced._", ""]
    errs = report["error_predictions"]
    L += ["## Ranked error candidates", ""]
    if not errs:
        L += ["No error candidates. This is the absence of a detected error, not a proof of "
              "correctness.", ""]
    for e in errs:
        L += [f"### {e['rank']}. {e['error_category']} — confidence {e['confidence']:.2f}", "",
              f"- **Location:** {e['location']}",
              f"- **What is wrong:** {e['description']}",
              f"- **Evidence:** {e.get('evidence') or '—'}",
              f"- **Verification route:** {e.get('verification_route') or '—'}",
              f"- **Graph items:** {', '.join(e['node_ids'] + e['edge_ids']) or '—'}",
              f"- **Minimal repair:** {e.get('minimal_repair') or '—'}", ""]
    L += ["## Graph statistics", "",
          f"- Nodes: {st['n_nodes']} · edges: {st['n_edges']}",
          f"- Failing nodes: {st['failing_nodes']} · failing edges: {st['failing_edges']}",
          f"- Provenance coverage: {g.get('audit', {}).get('provenance_coverage')}",
          f"- Quality-guard violations recorded: "
          f"{len(g.get('audit', {}).get('guard_violations', []))}", "",
          "| Proposition type | n |", "|---|---|"]
    L += [f"| {k} | {v} |" for k, v in sorted(st["proposition_types"].items())]
    L += ["", "| Relation type | n |", "|---|---|"]
    L += [f"| {k} | {v} |" for k, v in sorted(st["relation_types"].items())]
    L += ["", "## Verification-route distribution", "", "| Route | items |", "|---|---|"]
    L += [f"| {k} | {v} |" for k, v in sorted(st["route_distribution"].items())]
    L += ["", "| Node status | n |", "|---|---|"]
    L += [f"| {k} | {v} |" for k, v in sorted(st["node_status"].items())]
    L += ["", "## Nodes and edges requiring human review", ""]
    human = [i for i in g["nodes"] + g["edges"] if i["status"] == "HUMAN_REVIEW_REQUIRED"]
    if not human:
        L.append("None.")
    for i in human:
        iid = i.get("node_id") or i.get("edge_id")
        need = (i.get("verification") or {}).get("needed_information") or i.get("missing_context")
        text = i["span"]["quote"][:160] if "span" in i else i.get("rationale", "")[:160]
        L.append(f"- **{iid}** — {text} — _needs:_ {need}")
    L += ["", "## Formalisation attempts and failures", "",
          f"- Nodes routed to MATHEMATICAL_DEDUCTION: {st['math_nodes']}",
          f"- Formalisation attempted: {st['formalisation_attempted']}",
          f"- Lean candidates written to `formal_candidates.lean`: "
          f"{len(report['formal_candidates'])} (statements with `sorry`; not proofs)", ""]
    und = [i for i in g["nodes"] + g["edges"] if i["status"] == "UNDETERMINED"]
    L += ["## Limitations and unresolved ambiguities", "",
          f"- {len(und)} items are UNDETERMINED: the verifier could not settle them from the "
          "manuscript. They are not counted as correct.",
          "- No experiment was reproduced, no external code was run, and no literature was "
          "retrieved; LITERATURE_GROUNDED_CHECK is citation-grounded only.",
          "- Character offsets refer to the canonical ingested text (images replaced by "
          "placeholders); spans marked `fuzzy` or `unresolved` are approximate."]
    for i in und[:15]:
        iid = i.get("node_id") or i.get("edge_id")
        L.append(f"  - {iid}: {(i.get('verification') or {}).get('needed_information') or ''}")
    return "\n".join(L) + "\n"


def write_report(report: dict[str, Any], out_dir: Path) -> None:
    (out_dir / "verification_report.json").write_text(
        json.dumps(report, ensure_ascii=False, indent=1), encoding="utf-8")
    (out_dir / "verification_report.md").write_text(render_markdown(report), encoding="utf-8")
