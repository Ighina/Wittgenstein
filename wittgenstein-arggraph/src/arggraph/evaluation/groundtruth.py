"""SPOT workspace access: paper registry, ground truth (evaluation only), stratified split.

Ground truth is read ONLY here, by the evaluation and split commands. No
generation stage imports this module's `load_ground_truth`.
"""
from __future__ import annotations

import hashlib
import json
import random
import re
from collections import defaultdict
from pathlib import Path
from typing import Any

from ..schema import normalise_spot_category


def paper_registry(workspace: Path) -> list[dict[str, Any]]:
    """One entry per distinct manuscript. SPOT rows sharing an identical paper are merged."""
    by_hash: dict[str, dict[str, Any]] = {}
    for d in sorted(p for p in workspace.iterdir() if p.is_dir()):
        md = d / "paper.md"
        if not md.exists():
            continue
        digest = hashlib.sha256(md.read_bytes()).hexdigest()
        if digest not in by_hash:
            m = re.match(r"(\d+)", d.name)
            meta = {}
            if (d / "metadata.json").exists():
                meta = json.loads((d / "metadata.json").read_text(encoding="utf-8"))
            by_hash[digest] = {"paper_id": f"spot_{m.group(1)}" if m else d.name[:40],
                               "dirs": [], "paper_md": md, "sha256": digest,
                               "metadata": {k: meta.get(k) for k in
                                            ("title", "paper_category", "doi_or_arxiv")}}
        by_hash[digest]["dirs"].append(d.name)
    return sorted(by_hash.values(), key=lambda e: e["paper_id"])


def load_ground_truth(workspace: Path, entry: dict[str, Any]) -> list[dict[str, Any]]:
    """EVALUATION ONLY. Annotated errors of one manuscript (all merged SPOT rows)."""
    out: list[dict[str, Any]] = []
    for name in entry["dirs"]:
        path = workspace / name / "ground_truth.json"
        if not path.exists():
            continue
        for err in json.loads(path.read_text(encoding="utf-8")):
            out.append({
                "gt_id": len(out) + 1,
                "category": normalise_spot_category(err.get("_spot_category")),
                "raw_category": err.get("_spot_category"),
                "severity": err.get("_spot_severity"),
                "location": err.get("location") or "",
                "description": err.get("error_explanation") or err.get("rationale") or "",
                "source_dir": name,
            })
    return out


def stratified_split(workspace: Path, dev_size: int = 18, seed: int = 20261116
                     ) -> dict[str, Any]:
    """Stratify by the paper's (first) error category; every category in both splits if it can."""
    registry = paper_registry(workspace)
    by_cat: dict[str, list[str]] = defaultdict(list)
    for entry in registry:
        gt = load_ground_truth(workspace, entry)
        by_cat[gt[0]["category"] if gt else "Unknown"].append(entry["paper_id"])
    rng = random.Random(seed)
    total = len(registry)
    quota = {}
    for cat, ids in by_cat.items():
        q = max(1, round(len(ids) * dev_size / total))
        quota[cat] = min(q, len(ids) - 1) if len(ids) > 1 else 1
    # Adjust to hit dev_size exactly, moving the largest strata first.
    order = sorted(by_cat, key=lambda c: -len(by_cat[c]))
    i = 0
    while sum(quota.values()) != dev_size and i < 200:
        cat = order[i % len(order)]
        if sum(quota.values()) < dev_size and quota[cat] < len(by_cat[cat]) - 1:
            quota[cat] += 1
        elif sum(quota.values()) > dev_size and quota[cat] > 1:
            quota[cat] -= 1
        i += 1
    dev: list[str] = []
    for cat in sorted(by_cat):
        ids = sorted(by_cat[cat])
        rng.shuffle(ids)
        dev += ids[:quota[cat]]
    dev = sorted(dev)
    test = sorted(e["paper_id"] for e in registry if e["paper_id"] not in set(dev))
    return {"seed": seed, "dev": dev, "test": test,
            "category_counts": {c: {"total": len(v), "dev": quota[c]}
                                for c, v in sorted(by_cat.items())}}
