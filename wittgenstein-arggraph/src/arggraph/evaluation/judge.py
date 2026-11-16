"""LLM judge: align predicted errors with SPOT ground truth (cached per paper/condition)."""
from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from ..llm import call_agent, load_prompt, sha256_text


def _gt_listing(gt: list[dict[str, Any]]) -> str:
    return "\n\n".join(
        f"GT {g['gt_id']} — category: {g['category']}\n  location: {g['location']}\n"
        f"  annotation: {g['description']}" for g in gt)


def _pred_listing(preds: list[dict[str, Any]]) -> str:
    return "\n\n".join(
        f"PRED {i} — category: {p['error_category']}\n  location: {p['location']}\n"
        f"  description: {p['description']}"
        + (f"\n  evidence: {p['evidence']}" if p.get("evidence") else "")
        + (f"\n  quote: {p['quote']}" if p.get("quote") else "")
        for i, p in enumerate(preds))


def judge_predictions(backend: Any, gt: list[dict[str, Any]], preds: list[dict[str, Any]],
                      judge_model: str, cache_path: Path) -> dict[str, Any]:
    """Return {"pairs": [...]} with one entry per corresponding (gt, prediction) pair."""
    key = sha256_text(json.dumps([gt, [[p["error_category"], p["location"], p["description"],
                                        p.get("evidence"), p.get("quote")] for p in preds],
                                  judge_model, sha256_text(load_prompt("judge"))],
                                 ensure_ascii=False, sort_keys=True))
    if cache_path.exists():
        cached = json.loads(cache_path.read_text(encoding="utf-8"))
        if cached.get("key") == key:
            return cached
    if not gt or not preds:
        result: dict[str, Any] = {"key": key, "judge_model": judge_model, "pairs": [],
                                  "cost_usd": 0.0}
    else:
        gt_ids = {g["gt_id"] for g in gt}

        def validate(data: Any) -> list[str]:
            pairs = data.get("pairs") if isinstance(data, dict) else None
            if not isinstance(pairs, list):
                return ["top-level key `pairs` must be an array"]
            good = []
            for p in pairs:
                try:
                    g, i = int(p["gt_id"]), int(p["pred_index"])
                except (KeyError, TypeError, ValueError):
                    continue
                if g in gt_ids and 0 <= i < len(preds):
                    good.append({"gt_id": g, "pred_index": i,
                                 "same_error": bool(p.get("same_error")),
                                 "location_match": bool(p.get("location_match")),
                                 "reason": str(p.get("reason") or "")[:400]})
            data["pairs"] = good
            return []

        res = call_agent(backend, "JUDGE", "judge",
                         {"ground_truth_listing": _gt_listing(gt),
                          "prediction_listing": _pred_listing(preds),
                          "_gt": gt, "_preds": preds},
                         judge_model, validator=validate)
        result = {"key": key, "judge_model": judge_model, "pairs": res.data["pairs"],
                  "cost_usd": res.trace["cost_usd"]}
    cache_path.parent.mkdir(parents=True, exist_ok=True)
    cache_path.write_text(json.dumps(result, ensure_ascii=False, indent=1), encoding="utf-8")
    return result
