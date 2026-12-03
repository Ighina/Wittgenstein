#!/usr/bin/env python3
"""Coverage check for the extraction stage of orchestrate-math-v4.

v1's binding constraint on SPOT was extraction, not verification: 7 of 37
annotated results were never extracted and 8 more arrived truncated or split
from their proof. Nothing downstream can catch a statement it never sees.

This script is the deterministic half of the fix. Given a manuscript and the
snippets an extractor produced, it lists

  * every labelled result in the paper (Theorem 2.1, Lemma 4, Corollary 1.10,
    Claim 7, ...) and whether some snippet covers it,
  * every proof block and how much of it some snippet carries (start / middle /
    end probes -- a proof whose end probe is missing was cut short),
  * snippets that look truncated relative to the paper's own text.

It is ADVISORY. Header detection is regex over OCR'd markdown and will produce
some false positives (a sentence that happens to start "Theorem 2.1 implies")
and miss unlabelled results. The extractor resolves each item: add a snippet,
extend one, or mark the item a false positive with a reason.

Usage:
    python scripts/math_coverage_check.py PAPER.md SNIPPETS.json [--out REPORT.json]

SNIPPETS.json is either a list of snippets or an object with a "snippets" (or
"results") list. Each snippet needs "snippet_id" and "content"; "snippet_type",
"location" and "label" are used when present.

Exit status is 0 whenever the check ran, whatever it found.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any, Dict, List, Optional

RESULT_KINDS = (
    "Theorem|Lemma|Proposition|Corollary|Claim|Conjecture|Fact|Observation|"
    "Thm|Prop|Cor|Lem"
)
KIND_CANON = {"thm": "Theorem", "prop": "Proposition", "cor": "Corollary", "lem": "Lemma"}

_MARKUP = r"[\s>#*_]*"
_LABEL = r"(?:\d+(?:\.\d+)*[a-z]?(?![A-Za-z])|[A-Z](?![A-Za-z])(?:\.\d+)*)"
# "**Theorem 2.1.**", "### Lemma 4 (Name)", "Theorem A", and the
# number-first style "1.10. Corollary".
HEADER_RE = re.compile(
    rf"^{_MARKUP}(?:(?P<pre>\d+(?:\.\d+)*)\.?\s+)?[*_]*"
    rf"(?P<kind>(?i:{RESULT_KINDS}))\b\.?[*_]*\s*(?P<post>{_LABEL})?(?P<tail>.*)$"
)
PROOF_RE = re.compile(rf"^{_MARKUP}(?:Proof|Sketch of (?:the )?proof|Proof sketch)\b", re.I)
HEADING_RE = re.compile(r"^\s{0,3}#{1,6}\s")
QED_RE = re.compile(r"(□|∎|■|\\qed\b|\\blacksquare|\\square|Q\.E\.D\.)\s*[*_$]*\s*$")

MIN_STATEMENT_CHARS = 200      # below this a "short" snippet is not suspicious
TRUNCATION_RATIO = 0.6         # snippet carries < 60% of the paper's statement
PROBE_CHARS = 40
MAX_BLOCK_LINES = 400


def normalise(text: str) -> str:
    """Whitespace-, case- and markdown-insensitive form for substring probes."""
    return re.sub(r"[\s*_#>$\\{}]+", "", text).lower()


def canon_kind(kind: str) -> str:
    return KIND_CANON.get(kind.lower(), kind.capitalize())


def _looks_like_header(m: re.Match) -> bool:
    """Reject prose that merely starts with a reference to a result."""
    if not (m.group("pre") or m.group("post")):
        return False
    tail = (m.group("tail") or "").lstrip("*_ ")
    if not tail:
        return True
    if tail[0] in ".:([":
        return True
    # "Theorem 2.1 Let X be ..." is a header; "Theorem 2.1 implies that" is not.
    first = tail.split()[0].strip(".,;:") if tail.split() else ""
    prose_verbs = {
        "implies", "shows", "gives", "yields", "states", "says", "asserts", "is",
        "are", "was", "holds", "follows", "and", "or", "of", "in", "to", "that",
        "can", "does", "provides", "applies", "together", "with", "then", "we",
        "also", "below", "above", "for",
    }
    return first.lower() not in prose_verbs and first[:1].isupper()


def find_blocks(lines: List[str]) -> List[Dict[str, Any]]:
    """Locate result statements and proof blocks, with their line extents."""
    marks: List[Dict[str, Any]] = []
    for i, line in enumerate(lines):
        if len(line) > 2000:
            head = line[:300]
        else:
            head = line
        if PROOF_RE.match(head):
            marks.append({"type": "proof", "line": i})
            continue
        m = HEADER_RE.match(head)
        if m and _looks_like_header(m):
            marks.append(
                {
                    "type": "result",
                    "line": i,
                    "kind": canon_kind(m.group("kind")),
                    "label": m.group("post") or m.group("pre"),
                }
            )
    boundaries = sorted(
        {mk["line"] for mk in marks}
        | {i for i, ln in enumerate(lines) if HEADING_RE.match(ln)}
        | {len(lines)}
    )
    for mk in marks:
        nxt = next(b for b in boundaries if b > mk["line"])
        end = min(nxt, mk["line"] + MAX_BLOCK_LINES)
        if mk["type"] == "proof":
            for j in range(mk["line"], end):
                if QED_RE.search(lines[j]):
                    end = j + 1
                    break
        mk["end"] = end
        mk["text"] = "\n".join(lines[mk["line"] : end]).strip()
    # Attach each proof to the nearest preceding result.
    last_result: Optional[Dict[str, Any]] = None
    for mk in marks:
        if mk["type"] == "result":
            last_result = mk
        else:
            ref = re.search(
                rf"Proof\s+of\s+(?:the\s+)?({RESULT_KINDS})\s*({_LABEL})", mk["text"][:200]
            )
            if ref:
                mk["proves"] = f"{canon_kind(ref.group(1))} {ref.group(2)}"
            elif last_result is not None and mk["line"] - last_result["end"] <= 3:
                mk["proves"] = f"{last_result['kind']} {last_result['label']}"
            else:
                mk["proves"] = None
    return marks


def load_snippets(path: Path) -> List[Dict[str, Any]]:
    data = json.loads(path.read_text(encoding="utf-8"))
    if isinstance(data, dict):
        data = data.get("snippets") or data.get("results") or []
    return [s for s in data if isinstance(s, dict) and s.get("snippet_id")]


def probes(text: str) -> List[str]:
    """Start / middle / end probes of a block's normalised text."""
    norm = normalise(text)
    if len(norm) < PROBE_CHARS * 3:
        return [norm] if norm else []
    mid = len(norm) // 2
    return [
        norm[PROBE_CHARS : PROBE_CHARS * 2],          # skip the header itself
        norm[mid : mid + PROBE_CHARS],
        norm[-PROBE_CHARS * 2 : -PROBE_CHARS],        # skip a trailing QED mark
    ]


def check(paper_md: str, snippets: List[Dict[str, Any]]) -> Dict[str, Any]:
    lines = paper_md.splitlines()
    blocks = find_blocks(lines)
    norm_snips = [
        (
            s,
            normalise(str(s.get("content") or "")),
            # A result is covered "by name" only when the snippet is labelled
            # with it or OPENS with it. A proof that merely cites "Lemma 2.2"
            # somewhere in its body does not carry Lemma 2.2's statement.
            f"{s.get('label') or ''} | {str(s.get('content') or '')[:80]}",
        )
        for s in snippets
    ]

    def covering(block: Dict[str, Any], name: Optional[str]) -> List[Dict[str, Any]]:
        hits = []
        name_re = None
        if name:
            kind, label = name.split(" ", 1)
            k, lab = re.escape(kind), re.escape(label)
            # Anchored at the start of the label or of the content: either
            # "Theorem 2.1 ..." or the number-first "2.1. Theorem ...".
            name_re = re.compile(
                rf"(?:^|\| )[\s>#*_]*(?:{k}\b\.?[\s*_]*{lab}(?![\d.]*\d)(?![A-Za-z])"
                rf"|{lab}\.?\s+[*_]*{k}\b)",
                re.I,
            )
        ps = probes(block["text"])
        for s, norm, meta in norm_snips:
            matched = [p for p in ps if p and p in norm]
            by_name = bool(name_re and name_re.search(meta))
            if matched or by_name:
                hits.append(
                    {
                        "snippet_id": s["snippet_id"],
                        "snippet_type": s.get("snippet_type"),
                        "by_name": by_name,
                        "probes_matched": len(matched),
                        "probes_total": len(ps),
                        "chars": len(norm),
                    }
                )
        return hits

    results, proofs, seen = [], [], set()
    for b in blocks:
        if b["type"] == "result":
            name = f"{b['kind']} {b['label']}"
            if name in seen:      # restated later (intro, then body): first wins
                continue
            seen.add(name)
            hits = covering(b, name)
            stmt_chars = len(normalise(b["text"]))
            best = max((h["chars"] for h in hits), default=0)
            status = "covered"
            if not hits:
                status = "missing"
            elif (
                stmt_chars >= MIN_STATEMENT_CHARS
                and best < TRUNCATION_RATIO * stmt_chars
                and not any(h["probes_matched"] == h["probes_total"] for h in hits)
            ):
                status = "truncated_suspect"
            results.append(
                {
                    "name": name,
                    "line": b["line"] + 1,
                    "statement_chars": stmt_chars,
                    "status": status,
                    "snippets": [h["snippet_id"] for h in hits],
                    "head": b["text"][:160].replace("\n", " "),
                }
            )
        else:
            proof_types = {"PROOF", "PROOF_STEP"}
            hits = [
                h for h in covering(b, None)
                if (h.get("snippet_type") or "").upper() in proof_types or h["probes_matched"]
            ]
            matched = max((h["probes_matched"] for h in hits), default=0)
            total = len(probes(b["text"]))
            # Union of probes across snippets: a proof split over several
            # PROOF_STEP snippets is fine as long as all of it is carried.
            ps = probes(b["text"])
            union = sum(1 for p in ps if p and any(p in n for _, n, _ in norm_snips))
            status = "covered" if total and union == total else ("missing" if union == 0 else "partial")
            proofs.append(
                {
                    "proves": b.get("proves"),
                    "line": b["line"] + 1,
                    "end_line": b["end"],
                    "proof_chars": len(normalise(b["text"])),
                    "status": status,
                    "probes_matched": union,
                    "probes_total": total,
                    "best_single_snippet_probes": matched,
                    "snippets": [h["snippet_id"] for h in hits],
                    "head": b["text"][:120].replace("\n", " "),
                }
            )

    ragged = []
    for s, norm, _ in norm_snips:
        content = str(s.get("content") or "").rstrip()
        if content.endswith(("...", "…")) or content.count("$$") % 2 == 1:
            ragged.append(
                {"snippet_id": s["snippet_id"], "reason": "ends with an ellipsis or an unclosed $$"}
            )

    proved = {p["proves"] for p in proofs if p["proves"]}
    return {
        "summary": {
            "results_found": len(results),
            "results_missing": sum(r["status"] == "missing" for r in results),
            "results_truncated_suspect": sum(r["status"] == "truncated_suspect" for r in results),
            "proofs_found": len(proofs),
            "proofs_missing": sum(p["status"] == "missing" for p in proofs),
            "proofs_partial": sum(p["status"] == "partial" for p in proofs),
            "snippets": len(snippets),
            "snippets_ragged": len(ragged),
        },
        "results": results,
        "proofs": proofs,
        "results_without_proof_in_paper": [r["name"] for r in results if r["name"] not in proved],
        "ragged_snippets": ragged,
    }


def main(argv: Optional[List[str]] = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("paper", type=Path, help="manuscript markdown")
    ap.add_argument("snippets", type=Path, help="extracted snippets JSON")
    ap.add_argument("--out", type=Path, help="write the full report here (default: stdout)")
    args = ap.parse_args(argv)

    report = check(args.paper.read_text(encoding="utf-8"), load_snippets(args.snippets))
    text = json.dumps(report, indent=2, ensure_ascii=False)
    if args.out:
        args.out.write_text(text, encoding="utf-8")
        s = report["summary"]
        todo = [r for r in report["results"] if r["status"] != "covered"]
        todo_p = [p for p in report["proofs"] if p["status"] != "covered"]
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
        print(json.dumps(s))
        for r in todo:
            print(f"  RESULT {r['status']:<18} line {r['line']:>5}  {r['name']}: {r['head'][:90]}")
        for p in todo_p:
            print(
                f"  PROOF  {p['status']:<18} lines {p['line']}-{p['end_line']}  "
                f"proves={p['proves']}  probes {p['probes_matched']}/{p['probes_total']}"
            )
        for g in report["ragged_snippets"]:
            print(f"  RAGGED {g['snippet_id']}: {g['reason']}")
        print(f"Full report: {args.out}")
    else:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
        print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
