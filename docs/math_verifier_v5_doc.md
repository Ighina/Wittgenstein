# Math verifier v5 (`orchestrate-math-v5`)

**Status: the current definitive math verifier of this repo** (adopted
2026-12-03, superseding v1–v4). Recommended configuration: the `balanced`
profile with `--skip-cleanup`, full Lean scope.

A portable copy lives in the paperena-agent repository as
`math-verifier-v5/` (branch `version5`), next to v1's `math-verifier/` pack,
with a runner for the ai-scientist-papers cohort v1 verified. The scripts are
identical in both places: they find the Lean project from `$MATH_VERIFIER_ROOT`
or the nearest `MATH_VERIFICATION/`, and run from `.claude/` here or from the
pack's `plugin/` there.

v5 audits the mathematics of one paper **claim by claim**. It does not try to
formalise the paper. For every mathematical claim it decides whether the claim
is right, by which evidence, and what was left unchecked, and it writes a
report in the same schema as v1 (`orchestrate-math`), so every existing
evaluator reads it unchanged.

Contents: [1 Design](#1-design-in-one-page) · [2 Pipeline](#2-the-pipeline-step-by-step) ·
[3 Mechanical guarantees](#3-what-the-script-enforces-mechanically) ·
[4 Verdicts](#4-verdict-vocabulary-and-decision-table) · [5 Files](#5-where-everything-lives) ·
[6 Running it](#6-running-it) · [7 Outputs](#7-what-a-run-leaves-behind) ·
[8 Models and cost](#8-models-profiles-and-cost) · [9 Results](#9-measured-results) ·
[10 Environment](#10-environment-facts-and-known-traps) · [11 Limits](#11-known-limits-and-open-items)

---

## 1. Design in one page

v5 keeps v1's skeleton (read · extract · route · verify · fall back · report)
and replaces three stages:

| v1 stage | v5 replacement |
|---|---|
| Snippet extraction | A **claim inventory**: atomic claims addressed by line range (never truncated, never retyped), each with assumptions, definitions, dependencies, a formalisability class and a verification target. A deterministic check confirms every labelled result and every proof ending is covered. |
| `/verify-math-lean` (autoformalise, then prove whatever compiles) | **Freeze the statement first**, have an independent agent audit it against the paper, and only then prove `claim` **or** `¬ claim` underneath it. |
| `/verify-math` on one isolated excerpt | An **adversarial review of every claim** together with its proof and the claims it depends on, with counterexample search in Python. |

The governing idea: the main risk is not a wrong Lean proof, it is a Lean proof
of a vacuous or mistranslated statement. So statement auditing matters more
than proof automation, and a result counts only with **two keys**: the
compiler's verdict *and* an independent audit saying the Lean statement is the
paper's claim.

It adapts Scott Armstrong's *LeanAutoformalizationSkills* (statement freezing,
the five-bin binder audit, two-key PROVED, dependency ordering) from
whole-paper formalisation to claim auditing. Departures from that workflow:

- Statements are `def claim : Prop`, not theorems with a `sorry` body, so that
  refutation (`theorem refuted : ¬ claim`) is the same mechanical check as a
  proof and the statement file can be hashed whole.
- The independent statement auditor stands in for the human author's approval,
  because the pipeline runs unattended.
- No manifest ABI hashes, provider modules or landing guards: each claim is one
  self-contained file, so the only drift to guard is the statement's bytes.
- The dependency graph is the `depends_on` field of the inventory, not a
  separate database.

### Roles

| Role | Agent definition | Default model | Does | Never |
|---|---|---|---|---|
| Orchestrator | the skill itself | Opus | reads the paper, writes the claim inventory and the Lean **statements**, adjudicates, runs the report | — |
| Statement auditor | `.claude/agents/math-v5-statement-auditor.md` | Opus | decides whether each Lean statement *is* the paper's claim; fail-closed | edits Lean; reads proofs or reviews |
| Adversary | `.claude/agents/math-v5-adversary.md` | Opus | attacks every claim with its proof and dependencies; Python counterexamples; hint for the prover | writes Lean |
| Prover | `.claude/agents/math-v5-prover.md` | Sonnet | proves `claim` or `¬ claim` below the frozen statement | edits a frozen statement |
| Cleanup | `.claude/agents/math-v5-cleanup.md` | Haiku | strips dead code from settled proofs and re-verifies | changes a verdict |

All agents work under the same reading rule: only the manuscript and the audit
directory. Answer keys and earlier outputs next to the paper
(`ground_truth.json`, `judge-*.json`, `*verified_math*.json`, …) are never
opened, grepped or listed.

---

## 2. The pipeline, step by step

The authoritative text is `.claude/skills/orchestrate-math-v5/SKILL.md`. Every
mechanical step goes through `scripts/math_v5_audit.py`.

### Step 0 — Initialise (`init`)

Creates the audit directory `<paper_dir>/math-audit[-<tag>]/` (a leading
`orchestrate-math-` is dropped from the tag to keep Windows paths short) and a
Lean work directory `MATH_VERIFICATION/Paper/Paper/Audit/<RunKey>/{Claims,Proofs}`
inside the shared Lean project. Writes `audit/run.json` with all paths. **Runs
are resumable**: existing artefacts are reused and the run continues from the
first missing one.

### Step 1 — Read the manuscript

The whole paper is read with line numbers; every claim is addressed by line
range from here on.

### Step 2 — Claim inventory (`claims-check`)

The orchestrator writes `audit/claims.json`, `audit/notation.md` (symbol ·
meaning · where defined · intended Lean rendering) and `audit/assumptions.md`
(standing and implicit assumptions with line numbers).

One entry per **atomic** assertion:

| Field | Meaning |
|---|---|
| `claim_id`, `label`, `type`, `location` | `C03`, "Theorem 2.1 (ii)", one of THEOREM / LEMMA / PROPOSITION / COROLLARY / EQUATION / INEQUALITY / DERIVATION / PROOF_STEP / COMPLEXITY_BOUND / ALGORITHM_GUARANTEE / DEFINITION / APPLICATION / MATHEMATICAL_MODEL |
| `statement_lines`, `proof_lines` | 1-based inclusive line ranges; the script fills the verbatim text |
| `key_quote` | a short line copied from the statement; must be a substring of the paper |
| `restatement` | precise mathematical English |
| `assumptions`, `definitions`, `cited_results` | stated and implicit, with lines |
| `depends_on` | the claims its proof uses (acyclic) |
| `proof_strategy`, `error_potential` | how the paper proves it; where it could break |
| `formalizable` + note | `YES` / `PARTIALLY` / `NO` — about faithfulness, not difficulty |
| `verification_target` | `lean` / `python` / `informal` / `citation` |

Rules that matter for recall: theorems with parts are split; **load-bearing
proof steps are claims** (`PROOF_STEP` / `DERIVATION`), and so is every
application of an earlier or cited result to a specific object (`APPLICATION`:
"the hypotheses of X hold here"). When torn between `lean` and `informal`,
choose `lean`.

`claims-check` validates the schema, the line ranges, the quotes and the
dependency graph, assigns v1 `snippet_id`s, renders the human-readable
`audit/claims.md`, and runs the deterministic coverage check
(`scripts/math_coverage_check.py` → `audit/coverage.json`). Every item it lists
must be resolved or explained in `coverage_notes`.

### Step 3 — Statements and adversarial review (in parallel)

**3a. Lean statements (orchestrator).** For each `lean`-target claim, one file
`Claims/<ID>.lean`: a provenance docstring (location, verbatim statement,
translation notes, declared deviations), `namespace PaperAudit.<ID>`, optional
supporting definitions, and exactly one `def claim : Prop := …` with every
hypothesis as a binder. No theorem, proof, `sorry`, `axiom` or `instance`.
Hypotheses are never strengthened and conclusions never weakened; a claim the
paper states without a needed hypothesis is formalised **as written**, so Lean
can refute it.

**3b. Adversarial review (every claim, not only Lean ones).** Batches of at
most 8 claims that keep a result with its proof steps and dependencies. The
adversary follows the six passes of `.claude/skills/verify-math-deep/SKILL.md`
(restate · try to break the statement · audit the proof step by step ·
hypothesis ledger · cross-statement consistency · follow up hints) and adds:
aggressive counterexample search by computation (scripts kept in `checks/`),
missing-hypothesis analysis, alternate readings, and a `prove` / `refute` /
`unclear` hint for the prover. Output: `audit/adversary_<batch>.json`.

**3c. Freeze, then audit.**

1. `freeze --claim C01 C03 …` elaborates all listed statements in **one** Lean
   process, hashes each file (sha256 of the whole file) and registers it in
   `audit/manifest.json` as `FROZEN_UNPROVED`.
2. The statement auditor, per claim and in writing: blind back-translation of
   the Lean code; independent reconstruction of the paper's statement; a
   **five-bin binder table** (`SOURCE` / `STANDING` / `TYPING` / `DECLARED` /
   `EXCESS` — any `EXCESS` or dropped premise fails); conclusion and semantics
   check including Lean's total-function conventions (`x / 0 = 0`, truncated
   `ℕ` subtraction, `Real.sqrt`/`Real.log` off-domain, index bases); vacuity
   (a named witness); scope. Verdict: `FAITHFUL`, `FAITHFUL_WITH_DEVIATIONS`,
   `UNFAITHFUL` or `VACUOUS`. `record-audit` binds the verdict to the
   statement's hash.
3. A rejected statement is revised **once** and re-frozen with `--successor`
   (a new version; the old audit is void), then sent to a fresh auditor. Still
   failing, or rejected because the paper itself is underspecified → the claim
   is retargeted to `informal` (an assumption-gap candidate in the second
   case). Proof search never starts on a rejected statement.

### Step 4 — Prove or refute

`scaffold` creates `Proofs/<ID>.lean`: the frozen bytes, a separator line, and
a free area. At most two provers run in parallel, each with at most six claims
in dependency order and the adversary's hint. A prover ends each claim with
exactly one of `theorem proved : claim` or `theorem refuted : ¬ claim`
(optional extras: `nonvacuous`, `repaired`). After four failed cycles in one
direction it attacks the other; budget is 12 verify cycles per claim. A stuck
claim is left unsettled — a failed proof is never a finding.

`verify --claim <ID>` is the only evidence that counts, and the orchestrator
re-runs it itself for every reported status (see section 3).

**4b. Certify every counterexample in Lean.** Wherever the adversary or a
Python check reports a concrete counterexample to a `formalizable: YES` claim —
whatever its original target — the claim is formalised as printed, frozen,
audited and handed to a prover with the witness. Refutation at a witness is
the cheapest Lean work there is and turns "a script disagrees" into a
machine-checked error on an audited statement. If certification fails the
claim keeps its Python-based verdict, marked `refutation_basis: "python"`.

### Step 5 — Adjudicate

The orchestrator writes `audit/verdicts.json`: one verdict per claim (status,
`error_detected`, confidence, severity, exact quote, evidence, channels,
deviations, missing hypothesis) plus the paper-level verdict. The decision
table is in section 4.

### Step 6 — Cleanup (optional; off in the recommended configuration)

The cleanup agent removes dead code from settled proofs and re-verifies. It
never changed a verdict in testing and cost up to half an hour per paper, so
runs use `--skip-cleanup`.

### Step 7 — Report (`report`)

Assembles the v1-schema report, the human report, `findings.md`, and archives
the Lean files into the audit directory (the Lean project is gitignored). It
enforces the two-key rule and the quote check. A run is not complete until the
report JSON exists.

---

## 3. What the script enforces mechanically

`scripts/math_v5_audit.py` does everything an agent could get wrong by hand:

| Guarantee | How |
|---|---|
| A frozen statement cannot change silently | sha256 of the whole `Claims/<ID>.lean`; a changed file needs `freeze --successor`, which bumps the version and voids the old audit and proof |
| The proof is of the frozen statement | `verify` requires `Proofs/<ID>.lean` to start with the frozen bytes and separator (line endings normalised), else `STATEMENT DRIFT` |
| Statements contain no proof or assumption smuggling | statement files may not contain `sorry`, `admit`, `axiom`, `opaque`, `unsafe`, `implemented_by`, `native_decide`, `theorem`, `lemma`, `instance` |
| Proofs use no escape hatches | proof areas may not contain `axiom`, `admit`, `unsafe`, `implemented_by`, `native_decide`, `opaque`; `verify` appends `example : claim := proved` (or the `¬` form) and `#print axioms`, and accepts only `propext`, `Classical.choice`, `Quot.sound` — `sorryAx` fails |
| Exactly one direction per claim | both `proved` and `refuted` present → failure |
| Two-key rule | `report` downgrades a `PROVED` or Lean-`REFUTED` verdict to `UNSETTLED` unless the compiler agrees **and** the recorded statement audit is faithful for that hash |
| Findings quote the paper | an `exact_quote` that is not a substring of the paper is replaced |
| Inventory integrity | schema, line ranges, verbatim `key_quote`, acyclic `depends_on`, coverage of labelled results |
| The machine survives | at most `MATH_V5_LEAN_JOBS` (default 2) Lean compiles at once across all runs (OS file locks, released if a process dies); a timed-out compile is killed with its child process; the manifest is updated under a lock |

Subcommands: `init`, `claims-check`, `freeze`, `scaffold`, `verify`, `status`,
`record-audit`, `fork` (start a new tagged run from another run's inventory or
frozen statements, for ablations), `report`.

---

## 4. Verdict vocabulary and decision table

| `audit_status` | Meaning | v1 `status` |
|---|---|---|
| `PROVED` | Lean proof compiles on a statement audited faithful | `NO_ERROR` |
| `REFUTED` | Proof of the negation compiles on a faithful statement, or a verified counterexample | `ERROR_DETECTED` |
| `ASSUMPTION_GAP` | Needs a hypothesis the paper never states (false without it → error), or leaves an object undefined (→ unverifiable) | `ERROR_DETECTED` or `UNVERIFIABLE` |
| `REVIEWED_ERROR` | Lean not settled; the adversary found a specific, checkable defect at confidence ≥ 0.7 | `ERROR_DETECTED` |
| `REVIEWED_OK` | Lean not settled; the adversary completed its passes and found nothing | `NO_ERROR` |
| `NOT_FORMALIZABLE` | Cannot be stated faithfully and could not be reviewed either | `UNVERIFIABLE` |
| `UNSETTLED` | Formalised, neither direction proved, review inconclusive | `UNVERIFIABLE` |

Adjudication rules:

- A Lean `FAILED` is never a finding.
- A Lean `PASSED` settles the statement, not the paper's proof of it; a
  defective proof step is reported on the step's own claim.
- Lean wins a disagreement with the adversary when it is `PASSED`/`REFUTED` on
  a faithful statement; such a disagreement usually signals a mistranslation.
- A counterexample excluded by a hypothesis the paper **does** state elsewhere
  means the statement was mistranslated — revise it, it is not a finding.
- A refuted claim puts a note on every claim that depends on it; that is
  context, not a second finding.
- Confidence: 0.90–0.98 for Lean-settled results, capped at 0.85 for
  review-only results. `findings[]` holds errors at confidence ≥ 0.7.
- Paper verdict: `CRITICAL_ERRORS`, `MINOR_ERRORS`, `INCONCLUSIVE`, `NO_ERRORS`.

---

## 5. Where everything lives

### Skill, agents, attribution

| Path | What |
|---|---|
| `.claude/skills/orchestrate-math-v5/SKILL.md` | The orchestrator's instructions; the authoritative pipeline text |
| `.claude/agents/math-v5-statement-auditor.md` | Statement auditor role |
| `.claude/agents/math-v5-adversary.md` | Adversarial reviewer role |
| `.claude/agents/math-v5-prover.md` | Prover role (includes the Mathlib traps for this project) |
| `.claude/agents/math-v5-cleanup.md` | Cleanup role |
| `.claude/skills/verify-math-deep/SKILL.md` | The six-pass review method the adversary follows (shared with v4) |
| `.claude/skills/lean-statement-audit/` | Armstrong's statement audit; the auditor reads its binder-test sections |
| `.claude/skills/lean-search-discovery/`, `lean-proof-patterns/` | Referenced by the prover |
| `.claude/skills/lean-workflow/`, `lean-orchestrator/`, `lean-project-architecture/`, `lean-learnings/`, `lean-naming-style/`, `lean-elaboration/`, `lean-elaboration-test/`, `lean-public-release/`, `build-proof-dependency-graph/` | The rest of Armstrong's skills, installed unmodified; background for the design, not invoked by a run |
| `.claude/skills/LEAN_AUTOFORMALIZATION_SKILLS_NOTICE.md` | CC BY 4.0 attribution for the twelve copied skill folders |
| `LeanAutoformalizationSkills/` | The upstream checkout those folders were copied from (licence, provenance) |
| `new_implementation_plan.md` | The plan v5 was built from |

### Scripts and configuration

| Path | What |
|---|---|
| `scripts/math_v5_audit.py` | All mechanical steps (section 3) |
| `scripts/run_math_v5.py` | Driver for one paper: builds the prompt from the paper path, injects the role models, runs headless Claude Code, records tokens and cost per role |
| `scripts/batch_math_v5.py` | Several papers, strictly one at a time; skips finished papers; waits and resumes after a usage-limit stop |
| `scripts/math_v5_cost_report.py` | Cost and outcome tables from the usage logs |
| `scripts/math_coverage_check.py` | Deterministic coverage check called by `claims-check` (shared with v4) |
| `scripts/evaluate_math_systems.py` | Judged scoring against the annotation (shared by all versions) |
| `configs/math-v5-profiles.json` | Model per role: `premium`, `balanced` (default), `economy`, `mini` |
| `configs/spot-pat-mathcs.txt` | The SPOT Math/CS "Equation / proof" subset (29 entries, 26 papers) |
| `configs/spot-math-papers.txt` | All SPOT papers with an "Equation / proof" error |

### Lean and results

| Path | What |
|---|---|
| `MATH_VERIFICATION/Paper/` | Shared Lean project (Lean v4.35.0 + Mathlib, gitignored, never deleted) |
| `MATH_VERIFICATION/Paper/Paper/Audit/<RunKey>/{Claims,Proofs}/` | Working Lean files of one run |
| `MATH_VERIFICATION/.v5_lean_env.json`, `.v5_lean_slots/`, `.v5_agents/` | Cached `LEAN_PATH`, compile-slot locks, per-launch agent files |
| `task_specific_output/math-v5-cost/` | Cost tables (`v5_cost_report.md`, `spot8/`) and judged scores (`eval-bal/`, `eval-eco/`, `eval-spot8/`, `eval-pat/`) |
| `docs/math-verification.md` | Set-up for Lean and the `lean-lsp` MCP server; all versions |

---

## 6. Running it

Always from the repo root, with `PYTHONUTF8=1` on Windows.

```bash
# one paper, recommended configuration
PYTHONUTF8=1 python scripts/run_math_v5.py <paper.md> --tag bal --profile balanced --skip-cleanup

# first contact with a new kind of paper: one Lean claim only
PYTHONUTF8=1 python scripts/run_math_v5.py <paper.md> --tag bal --max-lean 1

# several papers, one at a time, resuming after usage-limit stops
PYTHONUTF8=1 python scripts/batch_math_v5.py --workspace-dir data/spot-workspace \
    --papers 0001 0002 0003 --tag bal --profile balanced --skip-cleanup

# resume or extend an interrupted run of one paper
PYTHONUTF8=1 python scripts/run_math_v5.py <paper.md> --tag bal --force --extra "<what to continue>"

# score, then cost
PYTHONUTF8=1 python scripts/evaluate_math_systems.py --workspace-dir data/spot-workspace \
    --tag orchestrate-math-v5-bal --judge-model claude-sonnet-5 --output-dir <dir>
PYTHONUTF8=1 python scripts/math_v5_cost_report.py data/spot-workspace/<paper_id> [...]
```

Driver options: `--profile`, `--orchestrator-model`, `--role-model ROLE=MODEL`
(repeatable), `--claims C03,C07`, `--max-lean N`, `--skip-cleanup`, `--extra`,
`--effort`, `--permission-mode` (default `auto`), `--max-budget-usd`,
`--timeout-min`, `--force`, `--dry-run`, `--usage-only SESSION --out FILE`.

The tag given to the driver is prefixed: `--tag bal` produces the report tag
`orchestrate-math-v5-bal`. The skill can also be invoked interactively as
`/orchestrate-math-v5 <paper> [--tag=…]`; the driver exists so that the prompt
is generated from the paper path and token use is recorded.

Run **one paper at a time** (section 10).

---

## 7. What a run leaves behind

Next to the paper:

```
<paper_dir>/
  paper_verified_math-orchestrate-math-v5-<tag>.json    report, v1 schema
  math-audit-v5-<tag>/
    audit/
      run.json                    paths of this run
      claims.json, claims.md      the inventory (machine / human)
      notation.md, assumptions.md
      coverage.json               deterministic coverage check
      manifest.json               per claim: version, statement hash, state, statement audit, Lean result
      adversary_<batch>.json      adversarial reviews
      statement_audit_<batch>.json
      prover_<batch>.json
      verdicts.json               adjudication
      findings.md
    checks/                       Python counterexample and verification scripts
    lean/                         archive of Claims/ and Proofs/
    reports/verification_report.md   per-claim report for a human
    logs/                         prompt, agents file, event stream, usage-<timestamp>.json
```

The report keeps every v1 field (`paper_name`, `paper_path`, `lean_project`,
`lean_project_kept`, `totals`, `results[]`, `findings[]`, `verdict`,
`verdict_confidence`, `summary`) and adds, without renaming anything:
`results[].audit` (audit status, deviations, missing hypothesis, channels),
the statement audit under `results[].lean_result`, extra `totals`
(`claims_proved`, `claims_refuted`, `assumption_gaps`, `not_formalizable`,
`unsettled`, `statements_frozen`, `statement_audits_failed`), `audit_summary`,
`audit_dir`, `pipeline`.

---

## 8. Models, profiles and cost

| Profile | Orchestrator | Auditor | Adversary | Prover | Cleanup |
|---|---|---|---|---|---|
| `premium` | Opus 5.5 | Opus | Opus | Opus | Sonnet |
| **`balanced`** (default) | Opus 5.5 | Opus | Opus | Sonnet | Haiku |
| `economy` | Sonnet 5.5 | Sonnet | Sonnet | Sonnet | Haiku |
| `mini` | Sonnet 5.5 | Sonnet | Haiku | Haiku | Haiku |

What the measurements say about where tokens matter:

- **Adversary** is the largest cost (about two thirds of a run when Lean scope
  is small) and where a smaller model costs precision. On the test paper,
  Sonnet as orchestrator and adversary flagged nearly the same errors as Opus
  at a fifth of the adversary's cost, but with half the inventory (21 claims
  against 41) and precision 0.30 against 0.71.
- **Prover**: Sonnet is enough. The compiler checks its work; it settled 12 of
  12 audited statements on the test paper.
- **Orchestrator**: its cost is mostly re-read context, so shorter sessions
  help more than a smaller model.
- **Cleanup**: negligible cost, long wall time, no effect on verdicts. Off.

Token accounting: `run_math_v5.py` reads the session transcripts and writes
`logs/usage-<timestamp>.json` with tokens per role and model and the CLI's
list-price cost (a subscription is not billed per token). A resumed run has
several usage files; the cost report sums them. `mini` has never been run.

Measured cost of the recommended configuration: about **$14 and 75 minutes per
paper** on SPOT (range $5.74–$34.29; the top is a 1,500-line paper).

---

## 9. Measured results

All scores use `scripts/evaluate_math_systems.py` with the Claude Sonnet 5
judge. Recall is over annotated errors; "out of scope" findings are real or
arguable issues that are not the annotated error.

**SPOT, Mathematics + Computer Science, "Equation / proof" errors (26 papers,
29 errors)** — the subset reported for Google's Paper Assistant Tool (PAT,
arXiv:2606.28277):

| System | Errors found | Recall | Findings | Macro precision | Spurious |
|---|---|---|---|---|---|
| PAT (Gemini 3.1 Pro), as reported | 26 / 29 | 89.7% | not reported | not reported | not reported |
| Gemini 3.1 Pro zero-shot, as reported | 16 / 29 | 55.2% | not reported | not reported | not reported |
| **v5 balanced** | **23 / 29** | **79.3%** | 269 | 0.28 | 0 |
| v3 | 16 / 29 | 55.2% | 243 | 0.14 | 1 |
| v1 | 15 / 29 | 51.7% | 89 | 0.25 | 2 |
| GPT-5.6 Terra zero-shot | 14 / 29 | 48.3% | 135 | 0.16 | 11 |
| Claude Opus 5 zero-shot | 13 / 28 | 46.4% | 169 | 0.12 | 2 |
| DeepSeek v4 Pro zero-shot | 13 / 29 | 44.8% | 147 | 0.18 | 9 |
| Claude Sonnet 5 zero-shot | 5 / 29 | 17.2% | 59 | 0.08 | 6 |

Lean across the 26 runs: 230 claims proved, 49 refuted, 29 unsettled. Total
cost about $374 at list price, 32.6 hours of running.

Comparability with PAT: the subset is identical; the grader is not (PAT used
an unnamed LLM grader with a human audit of every grade). PAT reports recall
only — no precision, cap on findings, run count or cost.

Caveats on the v5 row: paper 0040's report is from the first debugging run
(one Lean claim); three papers appear twice in SPOT and were run once each
(reports for 0023, 0031, 0063 are copies, marked `reused_from`); v5 misses are
0016, 0024, 0038, 0042, 0051, 0061, not yet analysed.

**The eight SPOT papers v4 was run on**: v5 found 8 of 8 annotated errors (v1
and v3: 6 of 8; v4: 7 of 7 on the papers it finished), macro precision 0.29
against 0.22 for v1.

Per-paper files: `task_specific_output/math-v5-cost/eval-pat/` and
`eval-spot8/`.

---

## 10. Environment facts and known traps

- **Memory.** One Lean compile that imports Mathlib commits about 8 GB (3 GB
  resident) and takes about 160 s on the development machine (32 GB, Windows).
  The script caps concurrent compiles at `MATH_V5_LEAN_JOBS` (default 2); two
  papers in parallel still exhaust memory because each session starts its own
  Lean language server. One paper at a time.
- **Batch freezing.** Twelve statements elaborate in one process in about
  160 s; one by one they take half an hour.
- **Windows.** Prefix Python with `PYTHONUTF8=1`. Symlinks are not permitted,
  so Armstrong's skills are copied. Paths are close to the 260-character
  limit, hence the shortened audit directory name. The CLI is launched through
  a `.cmd` shim that strips `^` from arguments; the driver passes the agents
  file from a plain path for that reason.
- **Permissions.** The driver defaults to `--permission-mode auto`.
- **Usage limits.** A nested session that hits the subscription limit exits
  with code 1 and no report; `batch_math_v5.py` waits 30 minutes and resumes,
  up to `--retries` times.
- **After a killed run** check for orphaned `lean.exe` or
  `math_v5_audit.py verify` processes and stale `Proofs/_probe_*.lean` files.
- **Mathlib at Lean v4.35.0.** Renamed or removed lemmas and other traps are
  listed in the prover's prompt.
- **Never** delete `MATH_VERIFICATION/Paper`, and never read
  `ground_truth.json` in a paper directory during a run.

---

## 11. Known limits and open items

- **Finding volume.** About nine findings per paper, three times v1's. None
  were judged spurious on the PAT subset, but 167 of 269 were out of scope and
  38 duplicated a true positive. Raising the promotion threshold or
  de-duplicating by dependency are the obvious next steps.
- **Six missed errors** on the PAT subset, not yet classified (inventory gap,
  reviewed-but-passed, or below threshold).
- **Single runs.** Every number above is one run per paper; variance is
  unmeasured.
- **Grader.** Scores depend on an LLM judge with no human audit.
- **Statement audit is an agent, not a human.** It is the automated stand-in
  for author approval; `claims.md` and `Claims/*.lean` are complete after
  Step 3 for anyone who wants to review them.
- **Untested paths.** PDF input, the `premium` and `mini` profiles, and the
  `fork` ablation command have not been exercised end to end.
- **Leftover.** A toy test directory remains at
  `MATH_VERIFICATION/Paper/Paper/Audit/PToyT1/`.
