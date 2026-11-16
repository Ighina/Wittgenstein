"""Stage 1 — ingestion and multimodal normalisation (deterministic).

SPOT papers arrive as markdown with images embedded as base64 data URIs. This
stage produces the canonical paper representation: a canonical text (images
replaced by `[[FIGURE F001 | file: figures/F001.jpeg]]` placeholders, so every
character offset in the pipeline refers to this text), the extracted image
files, and stable IDs for sections, equations, figures, tables, theorem-like
statements, references and cross-references.

Nothing here reads ground truth.
"""
from __future__ import annotations

import base64
import binascii
import difflib
import json
import re
from pathlib import Path
from typing import Any

IMG_RE = re.compile(r"!\[([^\]]*)\]\(data:image/([a-zA-Z0-9.+-]+);base64,([A-Za-z0-9+/=\s]+?)\)")
HEADING_RE = re.compile(r"^(#{1,6})\s+(.+?)\s*$", re.M)
NUM_HEADING_RE = re.compile(r"^(\d{1,2}(?:\.\d{1,2}){0,3})\.?\s+([A-Z][^\n]{2,90})$", re.M)
BOLD_HEADING_RE = re.compile(r"^\*\*([^*\n]{3,90})\*\*\s*$", re.M)
EQ_RES = [
    re.compile(r"\$\$(.+?)\$\$", re.S),
    re.compile(r"\\\[(.+?)\\\]", re.S),
    re.compile(r"\\begin\{(equation|align|gather|multline|eqnarray)\*?\}(.+?)\\end\{\1\*?\}", re.S),
]
EQ_NUM_RE = re.compile(r"\\tag\{([^}]+)\}|\(\s*(\d{1,3}(?:\.\d{1,3})*[a-z]?)\s*\)\s*$")
FIG_CAPTION_RE = re.compile(r"^\**\s*(FIGURE|Figure|Fig\.?|FIG\.?)\s*(S?\d+[A-Za-z]?)\b", re.M)
TABLE_CAPTION_RE = re.compile(r"^\**\s*(TABLE|Table|Tab\.)\s*(S?\d+|[IVX]+)\b", re.M)
MD_TABLE_RE = re.compile(r"(?:^\|.*\|[ \t]*\n?){2,}", re.M)
HTML_TABLE_RE = re.compile(r"<table.*?</table>", re.S | re.I)
STATEMENT_RE = re.compile(
    r"^(?:#{1,6}\s*)?\**\s*(Theorem|Lemma|Proposition|Corollary|Definition|Assumption|Condition|"
    r"Remark|Claim|Conjecture|Hypothesis)\s+([0-9A-Z][0-9A-Za-z.]*)", re.M)
XREF_RE = re.compile(
    r"\b(Eqs?\.?|Equations?|Figs?\.?|Figures?|Tables?|Theorems?|Lemmas?|Propositions?|"
    r"Corollar(?:y|ies)|Sections?|Sec\.|Definitions?|Assumptions?)\s*~?\(?\s*"
    r"(S?\d{1,3}(?:\.\d{1,3})*[a-z]?)\)?")
REF_HEADING_RE = re.compile(r"^(?:#{1,6}\s*)?\**\s*(References|Bibliography|REFERENCES|"
                            r"Literature Cited|LITERATURE CITED)\**\s*$", re.M)
CITE_RE = re.compile(r"\[(\d{1,3}(?:\s*[,–-]\s*\d{1,3})*)\]")


def paper_short_id(dir_name: str) -> str:
    m = re.match(r"(\d+)", dir_name)
    return f"spot_{m.group(1)}" if m else re.sub(r"\W+", "_", dir_name)[:40]


def _extract_images(md: str, fig_dir: Path | None) -> tuple[str, list[dict[str, Any]]]:
    figures: list[dict[str, Any]] = []

    def repl(m: re.Match) -> str:
        idx = len(figures) + 1
        fid = f"F{idx:03d}"
        ext = {"jpeg": "jpeg", "jpg": "jpeg", "png": "png", "gif": "gif",
               "webp": "webp"}.get(m.group(2).lower(), "png")
        rel = f"figures/{fid}.{ext}"
        low_conf = False
        try:
            blob = base64.b64decode(re.sub(r"\s+", "", m.group(3)), validate=False)
            if fig_dir is not None:
                fig_dir.mkdir(parents=True, exist_ok=True)
                (fig_dir / f"{fid}.{ext}").write_bytes(blob)
            size = len(blob)
        except (binascii.Error, ValueError):
            low_conf, size = True, 0
        figures.append({"figure_id": fid, "file": rel, "bytes": size, "alt": m.group(1),
                        "low_confidence": low_conf, "label": None, "caption": None})
        return f"[[FIGURE {fid} | file: {rel}]]"

    return IMG_RE.sub(repl, md), figures


def _sections(text: str) -> list[dict[str, Any]]:
    heads: list[tuple[int, int, str]] = [(m.start(), len(m.group(1)), m.group(2).strip("* "))
                                         for m in HEADING_RE.finditer(text)]
    if len(heads) < 3:
        for m in NUM_HEADING_RE.finditer(text):
            heads.append((m.start(), m.group(1).count(".") + 1, f"{m.group(1)} {m.group(2)}"))
        for m in BOLD_HEADING_RE.finditer(text):
            heads.append((m.start(), 2, m.group(1)))
    heads = sorted(set(heads))
    out: list[dict[str, Any]] = []
    if not heads or heads[0][0] > 0:
        out.append({"section_id": "S000", "title": "Front matter", "level": 0, "start_char": 0})
    for start, level, title in heads:
        out.append({"section_id": f"S{len(out):03d}" if out and out[0]["section_id"] == "S000"
                    else f"S{len(out) + 1:03d}",
                    "title": title[:160], "level": level, "start_char": start})
    for i, sec in enumerate(out):
        sec["end_char"] = out[i + 1]["start_char"] if i + 1 < len(out) else len(text)
    return out


def _section_at(sections: list[dict[str, Any]], pos: int) -> dict[str, Any]:
    cur = sections[0]
    for sec in sections:
        if sec["start_char"] <= pos:
            cur = sec
        else:
            break
    return cur


def _nearby_caption(text: str, pos: int, end: int, regex: re.Pattern, window: int = 1800
                    ) -> tuple[str | None, str | None]:
    """Closest caption paragraph before or after an artifact."""
    best: tuple[int, str, str] | None = None
    lo, hi = max(0, pos - window), min(len(text), end + window)
    for m in regex.finditer(text, lo, hi):
        dist = pos - m.start() if m.start() < pos else m.start() - end
        para_end = text.find("\n\n", m.start())
        para = text[m.start(): para_end if para_end != -1 else hi].strip()
        label = f"{'Table' if m.group(1).lower().startswith('t') else 'Figure'} {m.group(2)}"
        if best is None or dist < best[0]:
            best = (dist, label, para[:1500])
    return (best[1], best[2]) if best else (None, None)


def ingest_paper(paper_md: Path, out_dir: Path | None, paper_id: str,
                 metadata: dict[str, Any] | None = None) -> dict[str, Any]:
    """Build the canonical representation; writes paper.json / paper.txt / figures/ to out_dir."""
    md = paper_md.read_text(encoding="utf-8")
    fig_dir = out_dir / "figures" if out_dir else None
    text, figures = _extract_images(md, fig_dir)
    sections = _sections(text)

    for fig in figures:
        pos = text.find(f"[[FIGURE {fig['figure_id']} ")
        fig["start_char"] = pos
        fig["section"] = _section_at(sections, pos)["section_id"]
        fig["label"], fig["caption"] = _nearby_caption(text, pos, pos + 40, FIG_CAPTION_RE)

    equations: list[dict[str, Any]] = []
    seen: list[tuple[int, int]] = []
    for rx in EQ_RES:
        for m in rx.finditer(text):
            if any(s <= m.start() < e for s, e in seen):
                continue
            seen.append((m.start(), m.end()))
            body = m.group(m.lastindex or 1).strip()
            num = EQ_NUM_RE.search(body)
            equations.append({"start_char": m.start(), "end_char": m.end(), "latex": body[:1200],
                              "number": (num.group(1) or num.group(2)) if num else None})
    equations.sort(key=lambda e: e["start_char"])
    for i, eq in enumerate(equations, 1):
        eq["equation_id"] = f"EQ{i:03d}"
        eq["section"] = _section_at(sections, eq["start_char"])["section_id"]

    tables: list[dict[str, Any]] = []
    spans: list[tuple[int, int]] = []
    for rx in (MD_TABLE_RE, HTML_TABLE_RE):
        for m in rx.finditer(text):
            label, caption = _nearby_caption(text, m.start(), m.end(), TABLE_CAPTION_RE, 900)
            spans.append((m.start(), m.end()))
            tables.append({"start_char": m.start(), "end_char": m.end(),
                           "content": m.group(0)[:4000], "label": label, "caption": caption,
                           "structured": True})
    for m in TABLE_CAPTION_RE.finditer(text):
        label = f"Table {m.group(2)}"
        if any(t["label"] == label for t in tables):
            continue
        end = text.find("\n\n", m.start())
        end = end if end != -1 else min(len(text), m.start() + 800)
        tables.append({"start_char": m.start(), "end_char": end, "content": "",
                       "label": label, "caption": text[m.start():end][:1500],
                       "structured": False, "low_confidence": True})
    tables.sort(key=lambda t: t["start_char"])
    for i, tb in enumerate(tables, 1):
        tb["table_id"] = f"T{i:03d}"
        tb["section"] = _section_at(sections, tb["start_char"])["section_id"]

    statements = []
    for i, m in enumerate(STATEMENT_RE.finditer(text), 1):
        statements.append({"statement_id": f"ST{i:03d}", "kind": m.group(1),
                           "number": m.group(2).rstrip("."), "start_char": m.start(),
                           "section": _section_at(sections, m.start())["section_id"]})

    references: list[dict[str, Any]] = []
    ref_head = None
    for ref_head in REF_HEADING_RE.finditer(text):
        pass  # keep the last match
    if ref_head:
        body = text[ref_head.end():]
        entries = re.split(r"\n(?=\s*(?:\[\d{1,3}\]|\d{1,3}\.\s))", body)
        for ent in entries:
            ent = ent.strip()
            if len(ent) > 20:
                mk = re.match(r"\[?(\d{1,3})[\].]", ent)
                references.append({"reference_id": f"R{len(references) + 1:03d}",
                                   "marker": mk.group(1) if mk else None, "text": ent[:400]})
    citations = {
        "references": references[:400],
        "in_text_count": len(CITE_RE.findall(text[: ref_head.start()] if ref_head else text)),
    }

    def resolve(kind: str, num: str) -> str | None:
        k = kind.lower()
        if k.startswith("eq"):
            return next((e["equation_id"] for e in equations if e["number"] == num), None)
        if k.startswith("fig"):
            return next((f["figure_id"] for f in figures
                         if (f["label"] or "").lower() == f"figure {num}".lower()), None)
        if k.startswith("tab"):
            return next((t["table_id"] for t in tables
                         if (t["label"] or "").lower() == f"table {num}".lower()), None)
        if k.startswith("sec"):
            return next((s["section_id"] for s in sections
                         if re.match(rf"{re.escape(num)}\b", s["title"])), None)
        return next((s["statement_id"] for s in statements
                     if s["kind"].lower()[:4] == k[:4] and s["number"] == num), None)

    cross_refs = [{"kind": m.group(1), "number": m.group(2), "start_char": m.start(),
                   "target": resolve(m.group(1), m.group(2))}
                  for m in XREF_RE.finditer(text)]

    paragraphs = []
    for m in re.finditer(r"[^\n]*\S[^\n]*(?:\n[^\n]*\S[^\n]*)*", text):
        paragraphs.append({"span_id": f"P{len(paragraphs) + 1:04d}", "start_char": m.start(),
                           "end_char": m.end(),
                           "section": _section_at(sections, m.start())["section_id"]})

    paper = {
        "paper_id": paper_id,
        "metadata": metadata or {},
        "n_chars": len(text),
        "sections": sections,
        "equations": equations,
        "figures": figures,
        "tables": tables,
        "statements": statements,
        "citations": citations,
        "cross_references": cross_refs,
        "raw_text_spans": paragraphs,
    }
    if out_dir:
        out_dir.mkdir(parents=True, exist_ok=True)
        (out_dir / "paper.txt").write_text(text, encoding="utf-8")
        (out_dir / "paper.json").write_text(json.dumps(paper, ensure_ascii=False, indent=1),
                                            encoding="utf-8")
    paper["text"] = text
    return paper


def load_ingested(ingest_dir: Path) -> dict[str, Any]:
    paper = json.loads((ingest_dir / "paper.json").read_text(encoding="utf-8"))
    paper["text"] = (ingest_dir / "paper.txt").read_text(encoding="utf-8")
    return paper


def artifact_index(paper: dict[str, Any], max_items: int = 400) -> str:
    """Compact human-readable index of stable IDs, shown to the agents."""
    lines = ["Sections:"]
    lines += [f"  {s['section_id']}: {s['title']}" for s in paper["sections"][:max_items]]
    if paper["figures"]:
        lines.append("Figures (view with the Read tool on the file path):")
        lines += [f"  {f['figure_id']}: file={f['file']}; label={f['label'] or 'unknown'}; "
                  f"caption={(f['caption'] or '')[:110]!r}" for f in paper["figures"][:max_items]]
    if paper["tables"]:
        lines.append("Tables:")
        lines += [f"  {t['table_id']}: label={t['label'] or 'unknown'}; "
                  f"caption={(t['caption'] or '')[:110]!r}" for t in paper["tables"][:max_items]]
    if paper["equations"]:
        lines.append("Displayed equations:")
        lines += [f"  {e['equation_id']}: number={e['number'] or '-'}; "
                  f"{' '.join(e['latex'].split())[:90]}" for e in paper["equations"][:max_items]]
    if paper["statements"]:
        lines.append("Theorem-like statements:")
        lines += [f"  {s['statement_id']}: {s['kind']} {s['number']}"
                  for s in paper["statements"][:max_items]]
    return "\n".join(lines)


# --------------------------------------------------------------------------
# Quote -> character offsets
# --------------------------------------------------------------------------

def _normalise(s: str) -> tuple[str, list[int]]:
    out, idx = [], []
    prev_space = True
    for i, ch in enumerate(s):
        if ch.isspace():
            if not prev_space:
                out.append(" ")
                idx.append(i)
            prev_space = True
        else:
            out.append(ch.lower())
            idx.append(i)
            prev_space = False
    return "".join(out), idx


def locate_quote(text: str, quote: str, norm_cache: dict | None = None
                 ) -> tuple[int | None, int | None, str]:
    """Find `quote` in `text`. Returns (start, end, match_quality)."""
    q = (quote or "").strip()
    if not q:
        return None, None, "unresolved"
    pos = text.find(q)
    if pos != -1:
        return pos, pos + len(q), "exact"
    cache = norm_cache if norm_cache is not None else {}
    if "norm" not in cache:
        cache["norm"], cache["idx"] = _normalise(text)
    ntext, idx = cache["norm"], cache["idx"]
    nq, _ = _normalise(q)
    nq = nq.strip()
    if not nq:
        return None, None, "unresolved"
    pos = ntext.find(nq)
    if pos != -1:
        return idx[pos], idx[min(pos + len(nq) - 1, len(idx) - 1)] + 1, "normalised"
    # Anchor on the head and tail of the quote (tolerates an elided/garbled middle).
    k = min(48, max(16, len(nq) // 3))
    head, tail = ntext.find(nq[:k]), ntext.find(nq[-k:])
    if head != -1 and tail != -1 and 0 <= tail - head <= 3 * len(nq):
        return idx[head], idx[min(tail + k - 1, len(idx) - 1)] + 1, "fuzzy"
    sm = difflib.SequenceMatcher(None, ntext, nq, autojunk=False)
    m = sm.find_longest_match(0, len(ntext), 0, len(nq))
    if m.size >= max(24, int(0.45 * len(nq))):
        start = max(0, m.a - m.b)
        end = min(len(ntext) - 1, start + len(nq) - 1)
        return idx[start], idx[end] + 1, "fuzzy"
    return None, None, "unresolved"
