# Handoff — orchestrate-math-v5 (branch `version5`)

State as of 2026-12-04. v5 is the definitive math verifier of this repo. Full
description, file map and commands: [`docs/math_verifier_v5_doc.md`](docs/math_verifier_v5_doc.md).
This page is what you need to pick the work up.

## Where things stand

| | status |
|---|---|
| v5 pipeline (skill, 4 role agents, scripts, profiles) | done, committed |
| SPOT, Math/CS "Equation / proof" subset (PAT's setting: 26 papers, 29 errors) | **done**: 23/29 found (79.3%), judged; results committed |
| SPOT, the 8 papers v4 was run on | done: 8/8 |
| Cost-performance (balanced vs economy) | done on one paper (SPOT 0040) |
| **PaperAudit** | **not started** — next |
| **FLOW** | **not started** — no workspace in this repo yet |
| Our own papers (ai-scientist-papers, the 39 v1 verified) | **running** from the paperena-agent pack; partial results on ai-scientist-papers branch `math-verifier-v5` |
| Miss analysis of the 6 SPOT errors v5 missed | not started (reading their annotations ends blind status on those papers) |

## Headline numbers (SPOT Math/CS equation/proof subset)

| System | Found | Recall | Findings | Macro precision |
|---|---|---|---|---|
| PAT (Gemini 3.1 Pro), as reported in arXiv:2606.28277 | 26/29 | 89.7% | n/r | n/r |
| **v5 balanced** | **23/29** | **79.3%** | 269 | 0.28 |
| v3 | 16/29 | 55.2% | 243 | 0.14 |
| v1 | 15/29 | 51.7% | 89 | 0.25 |
| Opus 5 zero-shot | 13/28 | 46.4% | 169 | 0.12 |

Judge: `scripts/evaluate_math_systems.py`, Claude Sonnet 5. Lean across the 26
runs: 230 proved, 49 refuted, 29 unsettled. Cost ≈ $374 list price, 32.6 h.
Misses: SPOT 0016, 0024, 0038, 0042, 0051, 0061. Caveats (grader differs from
PAT's; 0040's report is the one-Lean-claim debug run; 0023/0031/0063 reuse the
reports of their identical twins 0022/0030/0062, marked `reused_from`) are in
the doc, section 9.

## What is in this branch

- `.claude/skills/orchestrate-math-v5/`, `.claude/agents/math-v5-*.md`,
  `.claude/skills/verify-math-deep/`, Armstrong's `.claude/skills/lean-*`
  (+ `LEAN_AUTOFORMALIZATION_SKILLS_NOTICE.md`)
- `scripts/math_v5_audit.py`, `run_math_v5.py`, `batch_math_v5.py`,
  `math_v5_cost_report.py`, `math_coverage_check.py`
- `configs/math-v5-profiles.json`, `configs/spot-pat-mathcs.txt` (the 29
  entries), `configs/paperaudit-math-dev.txt` (v4's PaperAudit tuning subset)
- SPOT results: `data/spot-workspace/<id>/paper_verified_math-orchestrate-math-v5-bal.json`,
  `math-audit-v5-bal/` (claims, Lean files, Python checks, per-claim report,
  usage logs; raw `logs/stream.jsonl` left out as too large), the judge caches
  `judge-math-orchestrate-math-v5-bal-claude-sonnet-5.json`, and the economy
  run on 0040 (`math-audit-v5-eco/`)
- Scores and cost: `task_specific_output/math-v5-cost/` (`eval-pat/` is the
  PAT-subset table, `eval-spot8/` the v4 comparison, `spot8/` and the root
  files the per-role cost tables)
- Docs: `docs/math_verifier_v5_doc.md`, the v5 section of
  `docs/math-verification.md`, `CLAUDE.md` pointer, `new_implementation_plan.md`
  (the plan v5 was built from)

Not in git: the Lean project `MATH_VERIFICATION/Paper` (gitignored, ~7.4 GB;
rebuild with `lake new Paper math && lake build` under `MATH_VERIFICATION/`),
`LeanAutoformalizationSkills/` (upstream checkout; the copies in
`.claude/skills/` are what runs).

## Next: PaperAudit

The workspace has the SPOT layout (`data/paperaudit-workspace/<id>-<title>/paper.md`
+ `ground_truth.json`), 46 papers, so the same runner works. Run strictly one
paper at a time (memory), and never open `ground_truth.json` during a run.

```bash
# all papers (ids end with '-' so 1028 does not also match 10280)
ids=$(ls data/paperaudit-workspace | sed -E 's/^([0-9]+)-.*/\1-/')
PYTHONUTF8=1 python scripts/batch_math_v5.py --workspace-dir data/paperaudit-workspace \
    --papers $ids --tag bal --profile balanced --skip-cleanup --retries 20

# score (PaperAudit is the evaluator's default workspace)
PYTHONUTF8=1 python scripts/evaluate_math_systems.py --workspace-dir data/paperaudit-workspace \
    --tag orchestrate-math-v5-bal --judge-model claude-sonnet-5 \
    --output-dir task_specific_output/math-v5-cost/eval-paperaudit
```

`configs/paperaudit-math-dev.txt` (16 papers) is v4's tuning subset; v1–v4
PaperAudit numbers to compare against are under `task_specific_output/` and in
`HANDOFF.md`. Expect ≈ $14 and 75 min per paper; 46 papers ≈ 2.5 days of
running and $600–700 list price. The batch resumes by itself after usage-limit
stops (it waits `--retry-wait-min`, default 30, between attempts).

## Next: FLOW

No FLOW data is in this repo. To run v5 on it, convert it to the workspace
layout the runners and the evaluator share: one directory per paper,
`<id>-<title>/paper.md` (line-addressable Markdown or LaTeX), with the
annotation in `ground_truth.json` in the same schema as SPOT's (see
`src/evaluation/` and how `scripts/evaluate_math_systems.py` reads it), and a
`metadata.json`. Then run `batch_math_v5.py --workspace-dir data/flow-workspace …`
as above. Decide up front which FLOW subset matches whatever baseline you
compare against, and record the list in `configs/` (as
`configs/spot-pat-mathcs.txt` does) before looking at any result.

## Running v5 elsewhere

A portable copy of the pipeline lives in paperena-agent as `math-verifier-v5/`
(local branch `version5` there, built on the unmerged `math-verifier-pack`
branch that holds v1's pack). The scripts are byte-identical to this repo's;
they find the Lean project via `$MATH_VERIFIER_ROOT` or the nearest
`MATH_VERIFICATION/`, and in the pack load skills/agents from `plugin/`. The
same pack is vendored into ai-scientist-papers (branch `math-verifier-v5`,
`tools/math-verifier-v5/`) with the partial results on our papers and its own
`v5_handoff.md`.

## Things that cost time to learn

- **Memory.** One `import Mathlib` compile commits ≈ 8 GB. Two v5 papers in
  parallel exhausted a 32 GB machine and Claude Code killed both. The script
  caps compiles at `MATH_V5_LEAN_JOBS` (default 2); still run one paper at a time.
- **Batch freezing** (`freeze --claim C01 C02 …`) elaborates all statements in
  one Lean process: 12 statements in ≈ 160 s instead of ≈ 30 min.
- **Usage limits** end a nested `claude -p` session without a report; the batch
  runners wait and resume from the audit directory.
- **Windows.** `PYTHONUTF8=1`; paths near 260 characters (audit dirs are
  shortened to `math-audit-v5-<tag>`); the CLI's `.cmd` shim strips `^` from
  arguments (fixed: the agents file is passed from a plain path). The SSH remote
  for this repo has no key in Git Bash on this machine; push over HTTPS.
- **Blindness.** Never read a SPOT/PaperAudit `ground_truth.json` (or judge
  files) while a run or a pipeline change is in progress.

## Open items

1. Miss analysis of the 6 SPOT errors (inventory gap vs reviewed-and-passed vs
   below threshold) — the main lever toward PAT's 89.7%.
2. Finding volume: ≈ 9 findings/paper, 3× v1; none spurious but most out of
   scope. Try a higher promotion threshold or de-duplication by `depends_on`.
3. Variance: every number is one run per paper.
4. Untested: `premium` and `mini` profiles, PDF input, `fork` ablations.
5. Leftover: `MATH_VERIFICATION/Paper/Paper/Audit/PToyT1/` (toy dir).
