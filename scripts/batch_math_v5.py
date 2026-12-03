#!/usr/bin/env python3
"""Run orchestrate-math-v5 over several papers, strictly one at a time.

    PYTHONUTF8=1 python scripts/batch_math_v5.py --workspace-dir data/spot-workspace \
        --papers 0001 0002 0003 --tag bal --profile balanced --skip-cleanup

Papers are given by id prefix. A paper whose report already exists is skipped.
A run that exits without a report (usage limit, crash) is resumed from its
audit directory after --retry-wait-min minutes, up to --retries times. One
paper at a time on purpose: a Mathlib compile commits ~8 GB (see
docs/math-verification.md).
"""

from __future__ import annotations

import argparse
import subprocess
import sys
import time
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
RESUME = ("This run was interrupted and is being resumed; do not redo finished work. Run "
          "`math_v5_audit.py status` on the audit directory and inspect audit/ first, then continue "
          "from the first unfinished step of the skill through Step 7. Keep existing claims.json, "
          "adversary, statement-audit and prover files and any settled Lean results; partial proof "
          "files may be continued. Never launch Lean compiles in parallel.")


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--workspace-dir", default="data/spot-workspace")
    ap.add_argument("--papers", nargs="+", required=True, help="paper id prefixes, e.g. 0001 0002")
    ap.add_argument("--tag", required=True)
    ap.add_argument("--profile", default="balanced")
    ap.add_argument("--skip-cleanup", action="store_true")
    ap.add_argument("--retries", type=int, default=6)
    ap.add_argument("--retry-wait-min", type=float, default=30)
    ap.add_argument("--timeout-min", type=float, default=None)
    a = ap.parse_args()
    ws = (REPO / a.workspace_dir).resolve()
    full_tag = f"orchestrate-math-v5-{a.tag}"
    for prefix in a.papers:
        dirs = sorted(d for d in ws.glob(f"{prefix}*") if (d / "paper.md").exists())
        if len(dirs) != 1:
            print(f"[batch] {prefix}: expected one paper dir, found {len(dirs)}; skipped", flush=True)
            continue
        d = dirs[0]
        report = d / f"paper_verified_math-{full_tag}.json"
        audit = d / f"math-audit-v5-{a.tag}"
        attempt = 0
        while not report.exists() and attempt <= a.retries:
            cmd = [sys.executable, str(REPO / "scripts" / "run_math_v5.py"), str(d / "paper.md"),
                   "--tag", a.tag, "--profile", a.profile]
            if a.skip_cleanup:
                cmd.append("--skip-cleanup")
            if a.timeout_min:
                cmd += ["--timeout-min", str(a.timeout_min)]
            if audit.exists():
                cmd += ["--force", "--extra", RESUME]
            t0 = time.time()
            print(f"[batch] {time.strftime('%H:%M:%S')} {prefix} attempt {attempt + 1}"
                  f"{' (resume)' if audit.exists() else ''}", flush=True)
            rc = subprocess.run(cmd, cwd=str(REPO)).returncode
            print(f"[batch] {prefix} exit {rc} after {(time.time() - t0) / 60:.1f} min; "
                  f"report {'written' if report.exists() else 'MISSING'}", flush=True)
            attempt += 1
            if not report.exists() and attempt <= a.retries:
                # A session that dies within minutes is almost always the usage limit.
                print(f"[batch] waiting {a.retry_wait_min} min before resuming {prefix}", flush=True)
                time.sleep(a.retry_wait_min * 60)
        if report.exists() and attempt == 0:
            print(f"[batch] {prefix}: report exists; skipped", flush=True)
    print("[batch] done", flush=True)


if __name__ == "__main__":
    main()
