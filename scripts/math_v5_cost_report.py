#!/usr/bin/env python3
"""Cost / performance table for orchestrate-math-v5 runs.

    python scripts/math_v5_cost_report.py PAPER_DIR [PAPER_DIR ...] [--out-dir DIR]

Reads every <paper_dir>/math-audit-v5*/logs/usage*.json (one per session; a
resumed run has several, which are summed) and the matching report, and writes
a markdown table plus a CSV: tokens and list-price cost per run and per role,
wall time, and what the run settled. It never reads ground_truth.json; scoring
against the annotation is the job of scripts/evaluate_math_systems.py.

On Windows run with PYTHONUTF8=1.
"""

from __future__ import annotations

import argparse
import csv
import json
from pathlib import Path
from typing import Any, Dict, List

ROLE_ORDER = ["orchestrator", "statement-auditor", "adversary", "prover", "cleanup"]
TOK = ("input", "cache_read", "cache_write", "output", "total_tokens")


def load(p: Path) -> Any:
    return json.loads(p.read_bytes().decode("utf-8"))


def gather(paper_dir: Path) -> List[Dict[str, Any]]:
    rows = []
    for audit in sorted(paper_dir.glob("math-audit-v5*")):
        sessions = [load(f) for f in sorted((audit / "logs").glob("usage*.json"))]
        sessions = [s for s in sessions if s.get("by_role")]
        if not sessions:
            continue
        roles: Dict[str, Dict[str, float]] = {}
        for s in sessions:
            for role, r in s["by_role"].items():
                acc = roles.setdefault(role, {**{k: 0 for k in TOK}, "cost": 0.0, "agent_calls": 0, "api_calls": 0})
                for k in TOK:
                    acc[k] += r.get(k, 0)
                acc["cost"] += r.get("cost_usd_est") or 0.0
                acc["agent_calls"] += r.get("agent_calls", 0)
                acc["api_calls"] += r.get("api_calls", 0)
        last = sessions[-1]
        report_path = paper_dir / f"paper_verified_math-{last.get('tag')}.json"
        out: Dict[str, Any] = {}
        if report_path.exists():
            rep = load(report_path)
            st: Dict[str, int] = {}
            for x in rep.get("results", []):
                k = (x.get("audit") or {}).get("audit_status", "?")
                st[k] = st.get(k, 0) + 1
            out = {"verdict": rep.get("verdict"), "claims": len(rep.get("results", [])),
                   "findings": len(rep.get("findings", [])), "status": st, "totals": rep.get("totals", {})}
        rows.append({
            "paper": paper_dir.name[:40], "tag": last.get("tag"), "profile": last.get("profile"),
            "models": last.get("models", {}), "scope": last.get("scope", {}), "sessions": len(sessions),
            "wall_min": round(sum(s.get("wall_s", 0) for s in sessions) / 60, 1),
            "cost": round(sum((s.get("total_cost_usd") or 0) for s in sessions), 2),
            "tokens": {k: int(sum(r[k] for r in roles.values())) for k in TOK},
            "roles": roles, "outcome": out,
        })
    return rows


def render(rows: List[Dict[str, Any]]) -> str:
    md = ["# orchestrate-math-v5: cost and outcome per run", "",
          "Cost is the list-price figure Claude Code reports for the tokens used (a subscription is not billed "
          "per token). `fresh` = uncached input + cache writes + output, the tokens that are new work; cache "
          "reads are the context re-sent on every turn.", "",
          "| run | profile (orch / audit / adv / prove / clean) | wall | cost | fresh tokens | output | cache reads "
          "| claims | Lean proved / refuted / failed | findings | verdict |",
          "|---|---|---|---|---|---|---|---|---|---|---|"]
    for r in rows:
        m, t, o = r["models"], r["tokens"], r["outcome"]
        tt = o.get("totals", {})
        fresh = t["input"] + t["cache_write"] + t["output"]
        md.append(f"| {r['tag']} | {r['profile']} ({str(m.get('orchestrator', '?')).replace('claude-', '')} / "
                  f"{m.get('statement-auditor')} / {m.get('adversary')} / {m.get('prover')} / {m.get('cleanup')}) | "
                  f"{r['wall_min']} min | ${r['cost']:.2f} | {fresh:,} | {t['output']:,} | {t['cache_read']:,} | "
                  f"{o.get('claims', '-')} | {tt.get('lean_passed', '-')} / {tt.get('lean_refuted', '-')} / "
                  f"{tt.get('lean_failed', '-')} | {o.get('findings', '-')} | {o.get('verdict', 'no report')} |")
    md += ["", "## Where the tokens went", ""]
    for r in rows:
        md += [f"### {r['tag']}", "",
               "| role | agent calls | API calls | fresh tokens | output | cache reads | est. cost | share |",
               "|---|---|---|---|---|---|---|---|"]
        total = sum(x["cost"] for x in r["roles"].values()) or 1.0
        for role in ROLE_ORDER + sorted(set(r["roles"]) - set(ROLE_ORDER)):
            x = r["roles"].get(role)
            if not x:
                continue
            fresh = x["input"] + x["cache_write"] + x["output"]
            md.append(f"| {role} | {x['agent_calls']} | {x['api_calls']} | {int(fresh):,} | {int(x['output']):,} | "
                      f"{int(x['cache_read']):,} | ${x['cost']:.2f} | {100 * x['cost'] / total:.0f}% |")
        md.append("")
    return "\n".join(md) + "\n"


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("paper_dirs", nargs="+")
    ap.add_argument("--out-dir", default="task_specific_output/math-v5-cost")
    a = ap.parse_args()
    rows: List[Dict[str, Any]] = []
    for d in a.paper_dirs:
        rows += gather(Path(d))
    out = Path(a.out_dir)
    out.mkdir(parents=True, exist_ok=True)
    md = render(rows)
    (out / "v5_cost_report.md").write_text(md, encoding="utf-8")
    with (out / "v5_cost_by_role.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["paper", "tag", "profile", "role", "model", "agent_calls", "api_calls", *TOK, "cost_usd_est"])
        for r in rows:
            for role, x in r["roles"].items():
                w.writerow([r["paper"], r["tag"], r["profile"], role, r["models"].get(role, ""), x["agent_calls"],
                            x["api_calls"], *[int(x[k]) for k in TOK], round(x["cost"], 4)])
    print(md)
    print(f"written: {out / 'v5_cost_report.md'}, {out / 'v5_cost_by_role.csv'}")


if __name__ == "__main__":
    main()
