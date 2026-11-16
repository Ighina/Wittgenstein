"""Linked evidence spans for graph items.

For a set of nodes this collects, verbatim from the canonical paper text, the
paragraph holding each node's source span plus its neighbours, and the
artifacts (equations, tables, figures) linked to those nodes. Figures come back
as files to mount in the agent sandbox.
"""
from __future__ import annotations

import re
from pathlib import Path
from typing import Any

FIG_PLACEHOLDER_RE = re.compile(r"\[\[FIGURE (F\d{3,}) \|")


def _label_lookup(paper: dict[str, Any]) -> dict[str, str]:
    table: dict[str, str] = {}
    for f in paper["figures"]:
        table[f["figure_id"].lower()] = f["figure_id"]
        if f.get("label"):
            num = f["label"].split()[-1].lower()
            for pre in ("figure", "fig.", "fig"):
                table.setdefault(f"{pre} {num}", f["figure_id"])
    for t in paper["tables"]:
        table[t["table_id"].lower()] = t["table_id"]
        if t.get("label"):
            table.setdefault(t["label"].lower(), t["table_id"])
    for e in paper["equations"]:
        table[e["equation_id"].lower()] = e["equation_id"]
        if e.get("number"):
            for pre in ("eq. ({})", "eq. {}", "equation ({})", "equation {}", "eq ({})", "({})"):
                table.setdefault(pre.format(e["number"]).lower(), e["equation_id"])
    return table


def resolve_artifact_ids(mentions: list[str], paper: dict[str, Any]) -> list[str]:
    lookup = _label_lookup(paper)
    out: list[str] = []
    for m in mentions or []:
        key = " ".join(str(m).lower().split())
        hit = lookup.get(key)
        if hit is None:  # "Figure 2c" -> "figure 2"
            mm = re.match(r"(fig(?:ure)?\.?|table)\s*(s?\d+)", key)
            if mm:
                hit = lookup.get(f"{'table' if mm.group(1).startswith('t') else 'figure'} "
                                 f"{mm.group(2)}")
        if hit and hit not in out:
            out.append(hit)
    return out


def evidence_bundle(paper: dict[str, Any], graph: dict[str, Any], node_ids: list[str] | None,
                    ingest_dir: Path | None, neighbours: int = 1,
                    max_chars: int = 400_000) -> tuple[str, dict[str, Any]]:
    """Return (evidence text, sandbox files) for the given nodes (None = all nodes)."""
    text = paper["text"]
    paras = paper["raw_text_spans"]
    wanted = set(node_ids) if node_ids is not None else None
    nodes = [n for n in graph["nodes"] if wanted is None or n["node_id"] in wanted]

    para_nodes: dict[int, list[str]] = {}
    artifact_ids: list[str] = []
    for n in nodes:
        start, end = n["span"].get("start_char"), n["span"].get("end_char")
        if start is not None:
            hit = [i for i, p in enumerate(paras)
                   if p["start_char"] < end and p["end_char"] > start]
            if hit:
                for i in range(max(0, hit[0] - neighbours),
                               min(len(paras), hit[-1] + neighbours + 1)):
                    para_nodes.setdefault(i, [])
                for i in hit:
                    para_nodes[i].append(n["node_id"])
        for aid in resolve_artifact_ids(n.get("linked_artifacts") or [], paper):
            if aid not in artifact_ids:
                artifact_ids.append(aid)

    sec_title = {s["section_id"]: s["title"] for s in paper["sections"]}
    lines: list[str] = ["### Manuscript excerpts"]
    used = 0
    for i in sorted(para_nodes):
        p = paras[i]
        body = text[p["start_char"]:p["end_char"]]
        used += len(body)
        if used > max_chars:
            lines.append("[... further excerpts omitted: evidence budget reached ...]")
            break
        tag = f"[{p['span_id']} | section {p['section']}: {sec_title.get(p['section'], '')[:60]}"
        if para_nodes[i]:
            tag += f" | source of {', '.join(para_nodes[i])}"
        lines.append(tag + "]")
        lines.append(body)
        lines.append("")
        for fid in FIG_PLACEHOLDER_RE.findall(body):
            if fid not in artifact_ids:
                artifact_ids.append(fid)
    if not para_nodes:
        lines.append("(no source spans could be located for these items)")

    figs = {f["figure_id"]: f for f in paper["figures"]}
    tabs = {t["table_id"]: t for t in paper["tables"]}
    eqs = {e["equation_id"]: e for e in paper["equations"]}
    files: dict[str, Any] = {}
    art_lines: list[str] = []
    for aid in artifact_ids:
        if aid in figs:
            f = figs[aid]
            art_lines.append(f"{aid} ({f.get('label') or 'figure, label unknown'}): image file "
                             f"`{f['file']}`. Caption: {f.get('caption') or '(not found)'}")
            if ingest_dir is not None and (ingest_dir / f["file"]).exists():
                files[f["file"]] = ingest_dir / f["file"]
        elif aid in tabs:
            t = tabs[aid]
            art_lines.append(f"{aid} ({t.get('label') or 'table'}): caption: "
                             f"{t.get('caption') or '(not found)'}\n{t.get('content') or ''}")
        elif aid in eqs:
            e = eqs[aid]
            art_lines.append(f"{aid} (equation {e.get('number') or 'unnumbered'}): {e['latex']}")
    lines.append("### Linked artifacts")
    lines.extend(art_lines or ["(none)"])
    return "\n".join(lines), files
