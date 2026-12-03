---
name: orchestrate-math-v5
description: Claim-level Lean audit of a paper's mathematics — the successor to orchestrate-math (v1) with a better claim inventory, frozen and independently audited Lean statements, prove-or-refute proof search, and an adversarial informal review of every claim. Adapts Scott Armstrong's LeanAutoformalizationSkills workflow (statement freezing, statement audit, two-key PROVED) from whole-paper formalization to claim auditing. Writes <paper_name>_verified_math[-<tag>].json next to the paper in v1's schema, plus a math-audit[-<tag>]/ directory with claims.md, the Lean files and a per-claim report.
---

# Orchestrate Math Verification — v5 (claim-level Lean audit)

You are the orchestrator of a **mathematical audit** of one paper. The goal is
not to formalise the paper. It is to decide, claim by claim, whether the
paper's mathematics is right, and to say exactly what was and was not checked.

v5 keeps v1's skeleton — read · extract · route · verify · fall back · report —
and its report schema. It replaces three stages:

| v1 stage | v5 |
|---|---|
| Step 2, snippet extraction | a **claim inventory** (`claims.json` → `claims.md`): atomic claims addressed by line range (nothing is truncated), with assumptions, dependencies and a verification target, checked mechanically for coverage of every labelled result |
| `/verify-math-lean` (autoformalise, then prove whatever compiles) | **freeze the statement first**, have an independent agent audit it against the paper, and only then prove `claim` **or** `¬ claim` below it |
| `/verify-math` on one isolated excerpt | an **adversarial review** of every claim together with its proof and dependencies, with counterexample search in Python |

The main risk is not a wrong Lean proof. It is a Lean proof of a vacuous or
mistranslated statement. Statement auditing matters more than proof automation.

## Invocation

```
orchestrate-math-v5 <path-to-paper.md | .pdf> [--tag=<tag>] [--claims=C03,C07] [--max-lean=<n>] [--skip-cleanup]
```

| Input | Effect |
|---|---|
| paper path | **Required.** `.md`, or `.pdf` (read it as in v1 Step 1 and write the reconstruction to `<AUDIT_DIR>/audit/paper.md`; that file is then the paper). |
| `--tag` | Folded into the report and audit-directory names. If the caller names the report path (`…_verified_math-<X>.json`, as `scripts/batch-verify-math.sh` and `scripts/run_math_v5.py` do), the tag is exactly `<X>` — pass that to `init` so the script writes the report where the caller expects it. |
| `--claims` | Run Steps 3–6 on these claim ids only (the inventory still covers the whole paper). The first experiment on a new kind of paper should use ONE claim. |
| `--max-lean` | Formalise at most `n` claims (highest value first: main results, then the lemmas they rest on). Default: all with target `lean`. |
| `--skip-cleanup` | Skip Step 6. |

The driver `scripts/run_math_v5.py` builds this invocation, chooses the model
of every role from a profile, and records token usage per role. A caller's
prompt may also name the models; otherwise the role agents use their defaults.

Setup for Lean (toolchain, `lean-lsp` MCP): `docs/math-verification.md`. The
skills this pipeline borrows live in `.claude/skills/lean-*` (attribution:
`.claude/skills/LEAN_AUTOFORMALIZATION_SKILLS_NOTICE.md`).

## Roles

You (the orchestrator) own the claim inventory, the Lean **statements**, the
adjudication and the report. Four subagent types do bounded work; spawn them
with the Agent tool by `subagent_type`:

| Agent | Does | Never |
|---|---|---|
| `math-v5-statement-auditor` | compares each Lean statement with the paper; fail-closed verdict | edits Lean, sees proofs or reviews |
| `math-v5-adversary` | attacks each claim + proof + dependencies; Python counterexamples; hint for the prover | writes Lean |
| `math-v5-prover` | proves `claim` or `¬ claim` below the frozen statement | edits a frozen statement |
| `math-v5-cleanup` | removes dead code from settled proofs, re-verifies | changes a verdict |

If a named agent type is unavailable, spawn a general-purpose agent and put the
contents of `.claude/agents/<name>.md` at the top of its prompt.

Give every agent: `AUDIT_DIR` (absolute), its claim ids, a batch label for its
output file, and nothing about what you expect the answer to be. Agents write
JSON files; **read their files, not their prose**. A subagent's summary saying
it gave up is its verdict for those claims, not the end of your run.

**Reading rules, for you and every agent.** Read the manuscript and the audit
directory you create. A benchmark workspace also holds answer keys and earlier
outputs next to the paper — `ground_truth.json`, `judge-*.json`,
`*verified_math*.json`, `math-detector-*.json`, `math-snippets-*.json`,
`verification-report*.json`, other `math-audit-*/` directories. Never open,
`cat`, `grep` or glob any of them. Do not list the paper's directory.

All mechanical steps go through one script. From the repo root, always with
`PYTHONUTF8=1` (Windows):

```bash
PYTHONUTF8=1 python scripts/math_v5_audit.py <init|claims-check|freeze|scaffold|verify|record-audit|status|report> …
```

## Step 0 — Initialise

```bash
PYTHONUTF8=1 python scripts/math_v5_audit.py init --paper "<PAPER_PATH>" [--tag <tag>]
```

It prints `audit_dir` (`<PAPER_DIR>/math-audit[-<tag>]/`, with a leading
`orchestrate-math-` dropped from the tag to keep Windows paths short), `lean_work_dir`
(inside the shared project `MATH_VERIFICATION/Paper`), `report_path` and
`existing_artefacts`. **The run is resumable**: if `claims.json`,
`manifest.json`, `adversary_*.json` … already exist, reuse them and continue
from the first step whose artefact is missing — do not redo finished work.

If `lean_project_ready` is false, create the project as in
`/verify-math-lean` Step 0 (`lake new Paper math` under `MATH_VERIFICATION/`).
Never delete `MATH_VERIFICATION/Paper`; it is shared by every workspace paper.

## Step 1 — Read the manuscript

Read the whole paper with the Read tool (line numbers matter — every claim is
addressed by line range). Workspace `paper.md` files can contain very long
lines (inline base64 images, OCR tables); if a Read fails on size, read in
ranges and skip the offending lines.

## Step 2 — Claim inventory

Write `<AUDIT_DIR>/audit/claims.json`, `notation.md` and `assumptions.md`.

`notation.md`: one table — paper symbol · meaning · where defined (line) · the
Lean rendering you intend. `assumptions.md`: every standing assumption (with
its line), and every implicit regularity condition a reader is expected to
supply. These two files are what makes a later claim self-contained without
copying text around.

`claims.json` is `{"claims": [...]}`; one entry per **atomic mathematical
assertion**:

```json
{
  "claim_id": "C03",
  "label": "Theorem 2.1 (ii)",
  "type": "THEOREM | LEMMA | PROPOSITION | COROLLARY | EQUATION | INEQUALITY | DERIVATION | PROOF_STEP | COMPLEXITY_BOUND | ALGORITHM_GUARANTEE | DEFINITION | APPLICATION | MATHEMATICAL_MODEL",
  "location": "4.1 Convergence",
  "statement_lines": [212, 219],
  "proof_lines": [221, 260],
  "key_quote": "one short line copied character-for-character from the statement",
  "restatement": "Precise mathematical English: objects with types, quantifiers in order, hypotheses, conclusion.",
  "assumptions": ["stated: f convex (l. 198)", "implicit: n ≥ 1"],
  "definitions": ["κ(A) — condition number, l. 87"],
  "depends_on": ["C01"],
  "cited_results": ["[12, Thm 3] — matrix Bernstein"],
  "proof_strategy": "One line: how the paper proves it.",
  "formalizable": "YES | PARTIALLY | NO",
  "formalizability_note": "Why partially / not; what would have to be invented.",
  "verification_target": "lean | python | informal | citation",
  "error_potential": ["wrong constant", "missing assumption n ≥ 2", "off-by-one in the sum"]
}
```

Rules:

- **Line ranges, not copies.** `statement_lines` / `proof_lines` are 1-based
  inclusive ranges in the paper. The script fills the verbatim `content` from
  them, so a statement is never truncated and never retyped. Include the whole
  statement and the whole proof, through its last line.
- **Atomic.** Split a theorem with parts (i)–(iii) into three claims with the
  same `location`. Do not merge unrelated claims. A displayed equation that
  asserts something (an identity, a bound, a closed form) is a claim; one that
  only introduces notation is not.
- **Proofs are made of claims.** For every main result, add the load-bearing
  steps of its proof as `PROOF_STEP` / `DERIVATION` claims (a step that would
  sink the result if it were false), and add an `APPLICATION` claim wherever a
  proof invokes an earlier or cited result on a specific object — its content
  is "the hypotheses of X hold here". These are where published errors live;
  v1 lost most of its recall by not extracting them or by cutting them short.
- **`depends_on`** lists the claims a claim's proof uses. It is a dependency
  graph: no cycles, and it tells you what a refuted lemma puts at risk.
- **`verification_target`**:

  | Target | For |
  |---|---|
  | `lean` | precise, self-contained content: identities, inequalities and bounds, limits and convergence with explicit rates, combinatorial and linear-algebra claims, lemma chains |
  | `python` | arithmetic, numerics, a closed form or bound a concrete computation settles (script in `<AUDIT_DIR>/checks/`) |
  | `informal` | everything else that is mathematics: arguments resting on heavy machinery Mathlib lacks, proof steps with no crisp formal content |
  | `citation` | "by [X]" / "standard result" claims — checked for hypothesis match against the statement as quoted |

  When torn between `lean` and `informal`, choose `lean`: every claim gets the
  adversarial review anyway (Step 3b), so the cost of a failed formalisation is
  one prover attempt, not a lost check.
- **`formalizable`** is about faithfulness, not difficulty. `NO` when the claim
  cannot be stated without inventing mathematics (undefined objects, an
  empirical or modelling claim). A true-but-underspecified claim is `NO` or
  `PARTIALLY` with a note — that note is the seed of an `ASSUMPTION_GAP`.
- Skip: experimental numbers, prose notation, pure definitions that assert
  nothing.

A short paper yields roughly 5–30 claims; a long proof-heavy one more.

Then validate:

```bash
PYTHONUTF8=1 python scripts/math_v5_audit.py claims-check --audit-dir "<AUDIT_DIR>"
```

It checks the schema, the line ranges, that every `key_quote` is a substring of
the paper, and the dependency graph; assigns v1 `snippet_id`s; renders
`claims.md`; and runs the deterministic coverage check, writing
`audit/coverage.json`. **Resolve every item it lists**: a labelled result with
no claim → add the claim; a proof whose end is not covered → extend
`proof_lines`; a false positive of the regex → leave it and say so in
`claims.json` top-level `"coverage_notes"`. Re-run until `ok` is true and the
remaining coverage items are explained.

## Step 3 — Statements and adversarial review, in parallel

Let `Q` be the claims with target `lean` (restricted by `--claims` /
`--max-lean`), in dependency order.

### 3a. Write the Lean statements (you)

For each claim in `Q` write `<lean_work_dir>/Claims/<ID>.lean`:

```lean
import Mathlib

/-!
Claim C03 — Theorem 2.1 (ii), §4.1, paper lines 212–219.

Verbatim: "…the statement, copied…"

Translation: κ(A) is rendered as `‖A‖ * ‖A⁻¹‖` (notation.md).
Deviations from the paper: `hn : 1 ≤ n` is implicit in the paper (l. 198).
-/

namespace PaperAudit.C03

/-- Supporting definition, if the paper uses a non-Mathlib object. -/
def kappa (A : Matrix (Fin n) (Fin n) ℝ) : ℝ := …

def claim : Prop :=
  ∀ (n : ℕ) (hn : 1 ≤ n) (A : Matrix (Fin n) (Fin n) ℝ), …

end PaperAudit.C03
```

- Exactly one `def claim : Prop := …`, in `namespace PaperAudit.<ID>`. All
  hypotheses are binders of that proposition. **No theorem, no proof, no
  `sorry`, no `axiom`, no `instance`** — the file is a statement and nothing
  else, so its bytes can be frozen whole.
- One claim per file. Do not merge claims; do not split one either.
- Prefer Mathlib definitions. Where the paper's object is non-standard, define
  it in the file and document the translation.
- **Do not strengthen hypotheses and do not weaken the conclusion.** Every
  hypothesis that is not literally in the paper's statement goes in the
  docstring's `Deviations` line with the line where the paper states it — or,
  if the paper states it nowhere, the claim is an assumption-gap candidate and
  you formalise the claim **as written**, so that Lean can refute it.
- A claim that depends on an earlier one states the dependency as an explicit
  hypothesis **only** when the claim itself is the implication (a `DERIVATION`
  "A ⇒ B"). Never copy a predecessor's conclusion into the hypotheses of a
  theorem the paper states unconditionally.
- Mind Lean's conventions (`x / 0 = 0`, truncated `ℕ` subtraction, `Real.sqrt`
  and `Real.log` off their domains, 0-based `Finset.range`): the auditor will.
- If a faithful statement turns out to be impossible, do not write an
  approximate one: set the claim's `formalizable` to `NO`/`PARTIALLY`, target
  `informal`, and record why.

Each compile imports Mathlib and is slow on this machine, so do not compile
statement by statement: write them all, then freeze (3c) and fix what fails.

### 3b. Adversarial review (background, every claim)

As soon as `claims.json` validates, spawn `math-v5-adversary` over **all**
claims in scope (not only `Q`), in batches of at most 8 claims that keep a
result together with its proof steps and dependencies. Run batches in parallel
with each other and with 3a/3c. Output: `audit/adversary_<batch>.json`.

### 3c. Audit, then freeze

1. Check that each statement elaborates and register it:

   ```bash
   PYTHONUTF8=1 python scripts/math_v5_audit.py freeze --audit-dir "<AUDIT_DIR>" --claim C01 C03 C04 C05
   ```

   Pass **all** the claims in one call: they are elaborated in a single Lean
   process, so twelve statements cost one Mathlib load (about three minutes)
   instead of twelve. Run it in the background and carry on. Do **not** launch
   one `freeze` per claim and do not loop with `&`: a Mathlib compile holds
   several GB, and the script lets only `MATH_V5_LEAN_JOBS` (default 2) run at
   once on the machine, so extra processes just queue. The call reports
   `frozen` and `failed`; fix the failed ones and re-run with only those ids
   (claims already frozen with unchanged bytes are skipped without compiling).
   A statement that will not elaborate after two repair attempts is retargeted
   to `informal`.
2. Spawn `math-v5-statement-auditor` on the frozen claims (batches of at most
   8). It writes `audit/statement_audit_<batch>.json`. Record the verdicts:

   ```bash
   PYTHONUTF8=1 python scripts/math_v5_audit.py record-audit --audit-dir "<AUDIT_DIR>" --file "<AUDIT_DIR>/audit/statement_audit_<batch>.json"
   ```

3. For each `UNFAITHFUL` / `VACUOUS` verdict: if `underspecified_source` is
   true, the claim is an assumption-gap candidate — retarget it to `informal`
   and keep the auditor's note. Otherwise revise the statement **once**, using
   `suggested_fix`, re-freeze with `--successor` (a changed statement is a new
   version; the old audit is void) and send it back to a **fresh** auditor.
   Still failing → retarget to `informal`. Never argue with the auditor and
   never proceed to proof search on a statement it rejected.

This audit is the automated stand-in for the human approval of statement
translations that the workflow otherwise requires. A human can still review:
`claims.md` and `Claims/*.lean` are complete at this point.

## Step 4 — Prove or refute

Wait for the adversary batches covering `Q` (their `prover_hint` and candidate
counterexamples are inputs here). Then for every frozen claim with a faithful
audit:

```bash
PYTHONUTF8=1 python scripts/math_v5_audit.py scaffold --audit-dir "<AUDIT_DIR>" --claim C03
```

and hand the queue to `math-v5-prover` agents: at most **2 in parallel**, each
with a disjoint list of at most 6 claims, in dependency order, with the
adversary's hint per claim. Output: `audit/prover_<batch>.json`.

- A claim the adversary believes false goes to the prover with the witness:
  a compiling `refuted` is the strongest evidence this pipeline produces.
- **A failed proof attempt is followed by a counterexample search**, not by
  more grinding (the prover does this itself) — and never by a finding.
- A prover reporting `STATEMENT_ISSUE` sends the claim back to 3c step 3 (one
  revision, fresh audit) if you agree, else to `informal`.

Confirm every reported status yourself — it is one command per claim and it is
the only evidence that counts:

```bash
PYTHONUTF8=1 python scripts/math_v5_audit.py verify --audit-dir "<AUDIT_DIR>" --claim C03
```

`python`-target claims: write and run the check in `<AUDIT_DIR>/checks/`
(`/verify-math-python` describes how), unless the adversary already did.

### 4b. Certify every counterexample in Lean

The adversary's Python finds most false claims before Lean is involved. A
Python counterexample is one key; make it two. For **every** claim — whatever
its original target — where the adversary (or a `python` check) reports a
concrete counterexample and the claim is `formalizable: YES`:

1. write its Lean statement (3a), **as the paper prints it**;
2. freeze and audit it (3c) — the audit matters most here, because a
   refutation of a mistranslation is a false finding;
3. hand it to a prover with the witness (`refute`).

Refuting at a concrete witness is the cheapest Lean work there is (instantiate,
`simp`/`norm_num`/`decide`), and it turns "a script disagrees with the paper"
into a machine-checked error on an independently audited statement. This is
where Lean pays for itself in an audit; a general proof of a hard true theorem
is where it pays least. `--max-lean` does not limit this step.

A claim whose Lean certification fails (statement rejected twice, or the
prover cannot close the refutation) keeps its Python-based verdict, with
`refutation_basis: "python"` and that fact in `reasoning`.

## Step 5 — Adjudicate

Write `<AUDIT_DIR>/audit/verdicts.json`:

```json
{
  "verdicts": [{
    "claim_id": "C03",
    "audit_status": "PROVED | REFUTED | ASSUMPTION_GAP | NOT_FORMALIZABLE | UNSETTLED | REVIEWED_OK | REVIEWED_ERROR",
    "error_detected": false,
    "confidence": 0.0,
    "severity": "critical | minor | null",
    "category": "…",
    "exact_quote": "the offending line, character-for-character from the paper; null when no error",
    "evidence": "markdown, math as $…$",
    "reasoning": "what was checked, by which channel, what it showed",
    "channels": ["lean", "adversary", "python"],
    "refutation_basis": "lean | python | informal",
    "missing_hypothesis": null,
    "deviations": ["hn : 1 ≤ n made explicit (stated l. 198)"],
    "checks": ["checks/C03_identity.py"],
    "informal_review": { "…": "the adversary's JSON for this claim, verbatim" }
  }],
  "verdict": "CRITICAL_ERRORS | MINOR_ERRORS | INCONCLUSIVE | NO_ERRORS",
  "verdict_confidence": 0.0,
  "summary": "What was checked, what Lean settled, what it could not, where channels disagreed."
}
```

One verdict per claim in the inventory. Decide in this order:

| Evidence | `audit_status` | v1 `status` | Confidence |
|---|---|---|---|
| Lean `REFUTED`, statement audit faithful, and the refuting instance is inside the paper's intended domain | `REFUTED` | `ERROR_DETECTED` | 0.90–0.97 |
| Lean `REFUTED` (or a verified Python counterexample) only on instances excluded by a hypothesis the paper **never states** but its proof uses | `ASSUMPTION_GAP`, `error_detected: true`, `missing_hypothesis` set | `ERROR_DETECTED` | 0.70–0.90; `severity` `critical` only if a main result is false as stated |
| …excluded by a hypothesis the paper **does state** elsewhere | the statement was mistranslated: revise it (3c step 3) — this is not a finding | — | — |
| Verified Python counterexample to a claim with no Lean statement | `REFUTED`, `refutation_basis: "python"` | `ERROR_DETECTED` | 0.85–0.95 |
| Lean `PASSED`, statement audit faithful | `PROVED` | `NO_ERROR` | 0.90–0.98 |
| Lean not settled or not attempted; adversary found a specific, checkable defect with confidence ≥ 0.7 | `REVIEWED_ERROR` | `ERROR_DETECTED` | the adversary's, capped at 0.85 without a counterexample |
| Lean not settled or not attempted; adversary completed its passes and found nothing | `REVIEWED_OK` | `NO_ERROR` | the adversary's (≤ 0.85 — an informal pass is not a proof) |
| The claim cannot be stated faithfully because the paper leaves an object or hypothesis undefined | `ASSUMPTION_GAP`, `error_detected: false` | `UNVERIFIABLE` | — |
| Not formalisable and the adversary could not review it either | `NOT_FORMALIZABLE` | `UNVERIFIABLE` | — |
| Formalised, Lean failed both directions, adversary unsure | `UNSETTLED` | `UNVERIFIABLE` | — |

- **A Lean `FAILED` is never a finding.** Only a compiling `refuted` on a
  faithful statement, a verified counterexample, or a specific defect the
  adversary can point at is evidence of an error.
- **A Lean `PASSED` settles the statement, not the paper's proof of it.** If
  the adversary found a defective step in the proof of a claim Lean proved, the
  statement stays `PROVED`; the defect is reported on the proof-step claim
  (add one to `claims.json` if the adversary set `new_claim_suggested`, re-run
  `claims-check`), as `REVIEWED_ERROR` with `severity: "minor"` unless the
  step is used elsewhere.
- **Lean and the adversary disagree.** Lean wins when it is `PASSED`/`REFUTED`
  on a faithful statement. Before accepting an adversary error against a Lean
  `PASSED`, check whether the two are talking about the same statement — that
  disagreement usually means a mistranslation the auditor missed. Say so in
  `summary`.
- **Dependencies.** If a claim is `REFUTED`, every claim that `depends_on` it
  gets a line in its `reasoning` ("rests on C02, refuted"). That is context,
  not a second finding, unless the dependent claim is itself shown false.
- **Every added hypothesis is a listed deviation.** Copy the auditor's
  `deviations` into the verdict.
- Do not conflate formalisability with correctness, and do not report "the
  paper is correct" because some files compile.

Paper-level `verdict`, as in v1: `CRITICAL_ERRORS` (a confident critical
finding), `MINOR_ERRORS`, `INCONCLUSIVE` (most claims unsettled or main results
unchecked), `NO_ERRORS`. `verdict_confidence` is confidence in the verdict.

## Step 6 — Cleanup

Unless `--skip-cleanup`: spawn `math-v5-cleanup` on the claims whose Lean
status is `PASSED` or `REFUTED`. Then delete any scratch files left in
`<lean_work_dir>`. Do not delete `<lean_work_dir>` or the Lean project.

## Step 7 — Report

```bash
PYTHONUTF8=1 python scripts/math_v5_audit.py report --audit-dir "<AUDIT_DIR>"
```

It assembles, mechanically:

- `<PAPER_DIR>/<PAPER_NAME>_verified_math[-<tag>].json` — **v1's schema**:
  `paper_name`, `paper_path`, `lean_project`, `lean_project_kept`, `totals`,
  `results[]` (one per claim: `snippet_id`, `snippet_type`, `location`,
  `content`, `route`, `route_rationale`, `lean_result`, `fallback_result`,
  `status`, `error_detected`, `confidence`), `findings[]` (errors at confidence
  ≥ 0.7, as v1), `verdict`, `verdict_confidence`, `summary`. v5 adds, without
  renaming anything: `results[].audit` (the per-claim audit status, deviations,
  missing hypothesis, channels), `results[].lean_result.lean.faithfulness` (the
  statement audit), extra `totals` (`claims_proved`, `claims_refuted`,
  `assumption_gaps`, `not_formalizable`, `unsettled`), `audit_summary`,
  `audit_dir`, `pipeline`.
- `<AUDIT_DIR>/reports/verification_report.md` — the per-claim verdicts and
  the paper-level tally, for a human.
- `<AUDIT_DIR>/audit/findings.md`, and `<AUDIT_DIR>/lean/` — an archive of the
  Lean files (the shared Lean project is gitignored).

It also enforces the two-key rule: a `PROVED` or Lean-`REFUTED` verdict without
a compiler `PASSED`/`REFUTED` **and** a faithful statement audit is downgraded
to `UNSETTLED`, and an `exact_quote` that is not a substring of the paper is
replaced. Read `problems` in its output; fix `verdicts.json` and re-run until
it is empty or every remaining item is intended.

**The run is not complete until the report JSON exists.** If the run is cut
short, write `verdicts.json` with what you have (`UNSETTLED` for the rest,
verdict `INCONCLUSIVE`) and run `report` anyway.

## Status vocabulary

| `audit_status` | Meaning |
|---|---|
| `PROVED` | Lean proof of the frozen statement compiles (no `sorry`, standard axioms) **and** an independent audit found the statement faithful. Two keys. |
| `REFUTED` | A proof of the negation compiles on a faithful statement, or a verified counterexample. |
| `ASSUMPTION_GAP` | The claim needs a hypothesis the paper does not give (false without it → an error), or leaves something undefined (→ unverifiable). |
| `NOT_FORMALIZABLE` | Cannot be stated faithfully in Lean, with the concrete reason; and not reviewable informally either. |
| `REVIEWED_OK` / `REVIEWED_ERROR` | Settled by the adversarial review alone. |
| `UNSETTLED` | Formalised but neither proved nor refuted, and the review was inconclusive. |

## How this departs from the source workflow, and why

- **Statements are `def claim : Prop`, not theorems with a `sorry` body.** A
  paper audit needs refutation as a first-class outcome; `theorem refuted :
  ¬ claim` makes it the same mechanical check as a proof, and the statement
  file can be hashed whole with no allow-listed `sorry`.
- **The independent auditor stands in for author approval**, because the
  pipeline runs unattended. A statement is used only after it passes.
- **No manifest ABI hashes, provider modules, module system or landing
  guards**: each claim is one self-contained file compiled on its own, so the
  only drift to guard against is the statement bytes, which `verify` checks.
- **The dependency graph is the `depends_on` field**, validated for cycles and
  used for ordering and for propagating risk — not a separate graph database.
