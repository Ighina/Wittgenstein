# Math verification, version 5 — how the pipeline works, shown on a real paper

`orchestrate-math-v5` checks the mathematics of a paper claim by claim. This page walks
through every stage of the pipeline using the artefacts of an actual run, so each step can
be seen with real inputs and outputs. The reference description (every file, every
option, all measured results) is [`docs/math_verifier_v5_doc.md`](docs/math_verifier_v5_doc.md);
the handoff for continuing the work is [`v5_handoff.md`](v5_handoff.md).

**The worked example** is SPOT paper 0006, *Efficient Fault-Tolerant Single Qubit Gate
Approximation And Universal Quantum Computation Without Using The Solovay-Kitaev Theorem*,
run with the `balanced` profile (Opus orchestrator, auditor and adversary; Sonnet prover).
Every artefact quoted below is in
`data/spot-workspace/0006-…/math-audit-v5-bal/` and
`data/spot-workspace/0006-…/paper_verified_math-orchestrate-math-v5-bal.json`.
Quotes are shortened with `…`; nothing else is edited.

The run took 45 minutes and $5.74 at list price. It listed 14 claims, proved 3 in Lean,
refuted 2 (C06 in Lean, C05 by computation), reported 6 critical findings, and gave the verdict
`CRITICAL_ERRORS` (confidence 0.92). Against SPOT's annotation the judge matched one finding
to the paper's annotated error (recall 1.0) and counted 3 of the 6 findings as true
positives (precision 0.5); the others were real but outside the annotated error.

```
paper.md ──► 0 init ──► 1 read ──► 2 claim inventory ──► coverage check
                                         │
                 ┌───────────────────────┼──────────────────────────┐
                 ▼                       ▼                          │
     3a Lean statements          3b adversarial review              │
                 │                (every claim, Python checks)      │
                 ▼                       │                          │
     3c freeze (sha256) ─► statement audit (five-bin binder test)   │
                 │                       │ witnesses, hints         │
                 ▼                       ▼                          │
     4 prove `claim` or refute `¬ claim` (+ 4b certify counterexamples)
                 │                                                  │
                 ▼                                                  ▼
     5 adjudicate (two-key rule) ─► 7 report (v1 schema) ─► replay ─► score
```

---

## Stage 0 — The driver starts one headless session

```bash
PYTHONUTF8=1 python scripts/run_math_v5.py "data/spot-workspace/0006-…/paper.md" \
    --tag bal --profile balanced --skip-cleanup
```

`run_math_v5.py` builds the prompt from the paper path, registers the four role agents
with the profile's model for each (`--agents`), runs `claude -p`, and afterwards reads the
transcripts to account for tokens and cost per role. The orchestrator's first mechanical
step is `math_v5_audit.py init`, which creates the audit directory and records where
everything lives (`audit/run.json`):

```json
{"pipeline": "orchestrate-math-v5", "tag": "orchestrate-math-v5-bal", "paper_lines": 55,
 "run_key": "P0006OrchestrateMathV5Bal",
 "lean_work_dir": "…/MATH_VERIFICATION/Paper/Paper/Audit/P0006OrchestrateMathV5Bal",
 "paper_sha256": "…", "lean_project_ready": true}
```

The paper's hash is recorded: a resumed run refuses to continue on a changed manuscript.

## Stage 1 — Read the manuscript

The orchestrator reads the whole of `paper.md` with line numbers. From here on every claim
is addressed by line range, so nothing is retyped or truncated.

## Stage 2 — The claim inventory

The orchestrator writes `audit/claims.json` (plus `notation.md` and `assumptions.md`).
Paper 0006 yields 14 atomic claims:

| id | type | claim | target | formalizable |
|---|---|---|---|---|
| C01 | INEQUALITY | phase-gate perturbation bound | lean | PARTIALLY |
| C02 | EQUATION | Kuperberg exponent value | python | YES |
| C03 | PROOF_STEP | full row rank over F₂ implies full row rank over ℝ | lean | YES |
| C04 | PROOF_STEP | Hv = w solvable and non-unique over ℝ | lean | YES |
| C05 | PROPOSITION | Eq. (4): transversal logical phase gate | informal | PARTIALLY |
| C06 | EQUATION | Eq. (6): transversal P(α)_L for Steane's code | lean | YES |
| C07–C09 | complexity / algorithm claims | O(n³) extension, recursion, gate count | informal | NO |
| C10 | EQUATION | the required gate-set index m | informal | PARTIALLY |
| C11 | THEOREM | main result: O(log 1/ε · log log 1/ε ···) gates | informal | NO |
| C12, C13 | cited results | lower bound, Euler decomposition | citation | |
| C14 | PROOF_STEP | Eq. (3): magic-state teleportation | informal | NO |

One entry in full (shortened):

```json
{
 "claim_id": "C06",
 "label": "Eq. (6): transversal P(α)_L for Steane's seven-qubit code",
 "type": "EQUATION", "location": "Method", "statement_lines": [35, 49],
 "key_quote": "P(α)_L = P(−α) ⊗ P(α) ⊗ 1^⊗4 ⊗ P(α).",
 "restatement": "With the Steane code basis states |ℓ⟩_L of Eq. (5), the 7-qubit operator U(α) = P(−α) ⊗ P(α) ⊗ 1^⊗4 ⊗ P(α) satisfies U(α)|ℓ⟩_L = e^{iαℓ}|ℓ⟩_L … for every real α. … equivalent to: for each α there is θ with exp(iα(−x1+x2+x7)) = e^{iθ} e^{iαℓ} for all ℓ,a,b,c ∈ {0,1}, where x1=ℓ⊕a⊕b⊕c, x2=ℓ⊕a⊕b, x7=ℓ⊕c.",
 "depends_on": ["C05"],
 "proof_strategy": "Application of the method of Eq. (4) to the Steane code.",
 "formalizable": "YES",
 "verification_target": "lean",
 "error_potential": ["phase of codeword with a⊕b = c = 1 is e^{2iα}, not 1"]
}
```

`math_v5_audit.py claims-check` then validates it mechanically: schema, line ranges,
`key_quote` must be a substring of the paper, `depends_on` must be acyclic. It fills each
claim's verbatim text from its line range, renders `claims.md` for a human, and runs the
deterministic coverage check (`scripts/math_coverage_check.py` → `audit/coverage.json`),
which lists any labelled result or proof ending that no claim covers. For 0006 the check
found nothing missing. (On SPOT 0040 it flagged the proof of Theorem 2.4 as partially
covered; the orchestrator verified that the proof ends where the claim said and recorded
the false positive in `coverage_notes`.)

## Stage 3a — Lean statements, one per claim, no proofs

For each `lean`-target claim the orchestrator writes `Claims/<ID>.lean`: a provenance
docstring, `namespace PaperAudit.<ID>`, any supporting definitions, and exactly one
`def claim : Prop`. No theorem, proof, `sorry` or `axiom` is allowed in the file. The real
file for C06 (docstring shortened):

```lean
import Mathlib

/-!
Claim C06 — Eq. (6): transversal logical phase gate on Steane's seven-qubit code,
Method, paper lines 35–49.

Verbatim: Eq. (5) "|ℓ⟩_L = 1/(2√2) ∑_{a,b,c=0}^1 |ℓ + a + b + c, …⟩"; "… I obtain the following
logical implementation of the P(α) gate  P(α)_L = P(−α) ⊗ P(α) ⊗ 1^⊗4 ⊗ P(α)."

Translation: in Eq. (5) the additions are mod 2 … U(α) is diagonal in the computational basis
and multiplies that ket by exp(iα(−x₁ + x₂ + x₇)) …
Deviations from the paper: the claim is WEAKENED to allow an arbitrary global phase θ …
-/

namespace PaperAudit.C06
open Complex

def x1 (ℓ a b c : Bool) : ℕ := (xor (xor (xor ℓ a) b) c).toNat
def x2 (ℓ a b _c : Bool) : ℕ := (xor (xor ℓ a) b).toNat
def x7 (ℓ _a _b c : Bool) : ℕ := (xor ℓ c).toNat

def phaseCoeff (ℓ a b c : Bool) : ℤ :=
  -(x1 ℓ a b c : ℤ) + (x2 ℓ a b c : ℤ) + (x7 ℓ a b c : ℤ)

def claim : Prop :=
  ∀ α : ℝ, ∃ θ : ℝ, ∀ ℓ a b c : Bool,
    Complex.exp (((α * (phaseCoeff ℓ a b c : ℝ) : ℝ) : ℂ) * I)
      = Complex.exp ((θ : ℂ) * I) * Complex.exp (((α * (ℓ.toNat : ℝ) : ℝ) : ℂ) * I)

end PaperAudit.C06
```

The paper states an exact operator identity. The statement allows a global phase, which
makes the claim easier to satisfy. That is declared, and it matters later: refuting the
weaker statement refutes the paper's stronger one too.

A proved claim looks the same. C03 (a step of the paper's argument):

```lean
def claim : Prop :=
  ∀ (r n : ℕ) (H : Matrix (Fin r) (Fin n) ℤ),
    (∀ i j, H i j = 0 ∨ H i j = 1) →
    LinearIndependent (ZMod 2) (fun i : Fin r => fun j : Fin n => ((H i j : ℤ) : ZMod 2)) →
    LinearIndependent ℝ (fun i : Fin r => fun j : Fin n => ((H i j : ℤ) : ℝ))
```

## Stage 3b — Adversarial review of every claim (in parallel)

The adversary agents review all 14 claims in batches, each claim together with its proof
and its dependencies, following the six passes of `verify-math-deep` (restate, attack the
statement, audit the proof step by step, hypothesis ledger, cross-statement consistency,
follow-ups). They write Python checks into `checks/` and give the prover a hint.

The review of C06 (`audit/adversary_A.json`, shortened):

```json
{"claim_id": "C06", "outcome": "COUNTEREXAMPLE", "confidence": 0.97, "severity": "critical",
 "exact_quote": "P(α)_L = P(−α) ⊗ P(α) ⊗ 1^⊗4 ⊗ P(α).",
 "evidence": "Operator phase on |x⟩ is e^{iα(−x1+x2+x7)} … For ℓ=0, a⊕b=1, c=1 the exponent is 2; for every other ket of |0⟩_L it is 0. Script checks/C05_C06_steane.py: exponents on |0⟩_L kets [0,0,0,2,0,2,0,0] … Logical block at α=π/2: diag(0.5, 0.5i), leakage norm 0.866 …",
 "counterexample": "alpha = pi/2 … the ket a=1,b=0,c=1 … gets phase e^{2iα} = −1 while the ket a=b=c=0 gets phase 1. Not a global phase on |0>_L.",
 "prover_hint": "refute",
 "prover_note": "Exhibit two kets of |0>_L (a=b=c=0 and a=1,b=0,c=1) with phase exponents 0 and 2; at alpha=pi/2, e^{i pi} = -1 != 1."}
```

Claims with no Lean target get only this review. C09, the conclusion's gate count, was
found wrong by computation (`checks/C09_gatecount.py`):

```json
{"claim_id": "C09", "outcome": "COUNTEREXAMPLE", "confidence": 0.9,
 "exact_quote": "one obtains a computational efficient method to approximate any single qubit gate to an accuracy of ϵ using O(ϵ log[1/ϵ] log log[1/ϵ] ···) gates",
 "evidence": "The gate count O(ε log(1/ε) log log(1/ε) ⋯) tends to 0 as ε→0, yet approximating a generic gate needs at least one gate, and by the paper's own cited lower bound (l. 15) Ω(log 1/ε) gates. … ε·L(ε) = 2.6e-1 at ε=10⁻², 9.4e-3 at 10⁻⁴ … It also contradicts the Abstract/Introduction count …"}
```

## Stage 3c — Freeze, then an independent statement audit

```bash
python scripts/math_v5_audit.py freeze --audit-dir <AUDIT_DIR> --claim C01 C03 C04 C06 C10
```

All five statements are elaborated in one Lean process (one Mathlib load instead of five)
and each file is registered by its sha256 in `audit/manifest.json`:

```json
{"claim_id": "C06", "version": 1, "state": "FROZEN_UNPROVED",
 "statement_sha256": "1079fdcde2bc65b034855229e34be2a0e34d9a4d362d5c728d933aa6f4e1e3a3"}
```

Then a separate agent, which never sees proofs or reviews, decides whether each Lean
statement *is* the paper's claim. It back-translates the Lean code blind, reconstructs the
paper's statement independently, and sorts every binder into five bins (SOURCE, STANDING,
TYPING, DECLARED, EXCESS — any EXCESS fails). For C06 (`audit/statement_audit_S1.json`):

```json
{"claim_id": "C06", "verdict": "FAITHFUL_WITH_DEVIATIONS", "scope": "FULL_CLAIM",
 "binders": [
  {"binder": "α : ℝ", "bin": "SOURCE", "citation": "l. 47 P(α) for arbitrary α (Eq. (2), l. 21)"},
  {"binder": "∃ θ : ℝ (global phase)", "bin": "DECLARED", "citation": "… the instance ℓ=a=b=c=0 has phaseCoeff = 0 … forcing e^{iθ} = 1, so the existential is equivalent to exact equality"},
  {"binder": "ℓ a b c : Bool with mod-2 bit formulas x1, x2, x7", "bin": "TYPING", "citation": "Eq. (5), l. 37 …"},
  {"binder": "phaseCoeff = −x1 + x2 + x7", "bin": "TYPING", "citation": "Eq. (6), l. 47 …"}],
 "bin_counts": {"SOURCE": 1, "STANDING": 0, "TYPING": 2, "DECLARED": 1, "EXCESS": 0},
 "nonvacuity_witness": "No hypotheses; α = 0, θ = 0 makes every instance 1 = 1; α = π/2 is a nontrivial instance."}
```

The audit also rejects statements. C10 was judged `UNFAITHFUL`:

```json
{"claim_id": "C10", "verdict": "UNFAITHFUL", "scope": "WEAKENED_CONCLUSION",
 "first_mismatch": "Added hypothesis ε ≤ 1/2 restricts the paper's precision range ϵ ∈ (0,1] (l. 5); together with the conclusion weakened … a proof of the Lean statement would not certify the paper's claim. Also the paper never defines the iterated-log product precisely (l. 15, l. 53).",
 "underspecified_source": true}
```

Because the source itself is underspecified, C10 went no further in Lean; it was settled
by the adversarial review alone. A rejected statement never reaches proof search. This is
the stage that stops Lean from "proving" a mistranslation.

## Stage 4 — Prove `claim` or refute `¬ claim`

For each audited statement, `scaffold` creates `Proofs/<ID>.lean`: the frozen bytes, a
separator, and a free area. Provers (at most two in parallel) end each claim with exactly
one of `theorem proved : claim` or `theorem refuted : ¬ claim`. The prover got the
adversary's hint for C06 and refuted it in four compile cycles (`audit/prover_P1.json`):

```lean
-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C06.lean): DO NOT EDIT ====

namespace PaperAudit.C06

open Complex in
theorem refuted : ¬ claim := by
  intro h
  obtain ⟨θ, hθ⟩ := h (Real.pi / 2)
  have h1 := hθ false false false false
  have h2 := hθ false true false true
  have e1 : phaseCoeff false false false false = 0 := by decide
  have e2 : phaseCoeff false true false true = 2 := by decide
  rw [e1] at h1
  rw [e2] at h2
  simp at h1 h2
  rw [← h1] at h2
  norm_num at h2

end PaperAudit.C06
```

At α = π/2 the all-zero ket forces e^{iθ} = 1, while the ket (ℓ,a,b,c) = (0,1,0,1) forces
e^{iθ} = −1. C03, C04 and C01 were proved the same way (`theorem proved : claim`).

The verdict is mechanical, never the prover's say-so:

```bash
python scripts/math_v5_audit.py verify --audit-dir <AUDIT_DIR> --claim C06
```

`verify` checks that the proof file still starts with the frozen bytes (else
`STATEMENT DRIFT`), that the free area uses no `sorry`, `axiom`, `native_decide` and the
like, compiles the file with an appended `example : ¬ PaperAudit.C06.claim := …refuted` and
`#print axioms`, and accepts only the standard axioms:

```json
{"lean_status": "REFUTED", "axioms": {"refuted": ["propext", "Classical.choice", "Quot.sound"]},
 "problems": [], "elapsed_s": 125.5}
```

**4b.** Every Python counterexample to a formalizable claim is certified this way as well:
the claim is formalized as printed, frozen, audited, and refuted at the witness. When that
is not possible the claim keeps its Python-based verdict, marked `refutation_basis:
"python"`. That is what happened to C05, the general method of Eq. (4): the adversary's
Python showed that no real v makes the transversal product a logical phase gate for every
α, and C05's Lean evidence is its Steane instance, C06.

## Stage 5 — Adjudication under the two-key rule

The orchestrator writes `audit/verdicts.json`, one verdict per claim, using a fixed
decision table. C06:

```json
{"claim_id": "C06", "audit_status": "REFUTED", "error_detected": true, "confidence": 0.96,
 "severity": "critical", "refutation_basis": "lean", "channels": ["lean", "adversary", "python"],
 "reasoning": "Lean REFUTED on a statement audited FAITHFUL_WITH_DEVIATIONS. The global-phase weakening makes the claim easier to satisfy, so refuting it is stronger. The refuting instance alpha = pi/2 (logical S) is in the paper's intended domain. The adversary's Python agrees …"}
```

The 14 verdicts for 0006: PROVED C01, C03, C04; REFUTED C05, C06; REVIEWED_ERROR C08, C09,
C10, C11; REVIEWED_OK C02, C07, C12, C13, C14. A Lean `FAILED` is never a finding; review-only
verdicts are capped at confidence 0.85.

## Stage 6 — Cleanup (skipped)

The cleanup agent tidies settled proofs and re-verifies them. It never changed a verdict
in testing, so the recommended runs pass `--skip-cleanup`.

## Stage 7 — The report

```bash
python scripts/math_v5_audit.py report --audit-dir <AUDIT_DIR>
```

The report is assembled mechanically in v1's schema, so every v1 consumer reads it. The
script enforces the two-key rule (a `PROVED` or Lean-`REFUTED` verdict without a compiler
result *and* a faithful audit for that exact hash is downgraded to `UNSETTLED`) and replaces
any `exact_quote` that is not a substring of the paper. Totals and the first finding:

```json
"totals": {"snippets_extracted": 14, "routed_to_lean": 5, "lean_passed": 3, "lean_refuted": 1,
           "claims_proved": 3, "claims_refuted": 2, "statements_frozen": 5, "statement_audits_failed": 1, …},
"findings": [
 {"snippet_id": "paper::EQUATION::1", "claim_id": "C06", "audit_status": "REFUTED",
  "severity": "critical", "confidence": 0.96, "verifier": "verify-math-lean",
  "exact_quote": "P(α)_L = P(−α) ⊗ P(α) ⊗ 1^⊗4 ⊗ P(α).", …},
 …],
"verdict": "CRITICAL_ERRORS", "verdict_confidence": 0.92
```

It also writes `reports/verification_report.md` for a human:

```
Mathematical audit:
- 14 claims identified
- 3 proved in Lean
- 2 refuted
- 0 assumption gaps
- 0 not formalizable without additional definitions
- 0 unsettled (Lean could not settle; informal review recorded)
- 1 frozen statements without a compiling proof or refutation

Verdict: CRITICAL_ERRORS (confidence 0.92)

… The core method fails: Eqs. (4) and (6) treat bitwise XOR as real addition, so the
transversal 'logical phase gate' is not logical (consistent with Eastin-Knill). …
```

and archives every statement and proof under `lean/` inside the audit directory.

## After the run — replay

```bash
python scripts/math_v5_audit.py replay --audit-dir <AUDIT_DIR>
```

The replay compiles every reported proof and refutation again from the archived files, in
one Lean process, and checks the frozen hashes and the axioms. It changes nothing except
`audit/replay.json`. For 0006:

```
C01 PASSED  → PASSED   ['propext', 'Classical.choice', 'Quot.sound']
C03 PASSED  → PASSED   ['propext', 'Classical.choice', 'Quot.sound']
C04 PASSED  → PASSED   ['propext', 'Classical.choice', 'Quot.sound']
C06 REFUTED → REFUTED  ['propext', 'Classical.choice', 'Quot.sound']
{"required": 4, "checked": 4, "complete": true}
```

Replay confirms the named declarations; faithfulness is what the statement audit records.

## Cost of this run

From `logs/usage-*.json` (Claude Code's list-price figures; a subscription is not billed per token):

| role | model | agent calls | cost |
|---|---|---|---|
| orchestrator | Opus | 1 | $2.00 |
| adversary | Opus | 2 | $2.25 |
| statement auditor | Opus | 1 | $0.75 |
| prover | Sonnet | 2 | $0.74 |
| **total** | | | **$5.74, 45 min** |

## A second example: an error hidden in a definition (SPOT 0040)

The first debug run of v5, on SPOT 0040 (*Explicit expression and fast algorithms for the
inverse of some matrices arising from implicit time integration*), shows the pipeline
catching an error that hides in a definition. The adversary computed that definition
(2.9) gives binom(cₙ, c₀) a spurious factor (−1)ⁿ, so with c_k = k it equals (−1)ⁿ instead
of 1. The binomial form of Theorem 2.2 (claim C11) was formalized as printed, the auditor
found the statement `FAITHFUL` with no added hypothesis, and Lean proved its negation at
n = 1, c = (0, 1), i = 0, j = 1. The same sign made Theorem 2.4 (i) and (ii) false, which
the review reported as dependent findings. The product form of Theorem 2.2 was proved.
Against the annotation this run had precision 0.71 and recall 1.0.

## Results at a glance

On SPOT's Mathematics + Computer Science "Equation / proof" subset (26 papers, 29
annotated errors, the setting of PAT, arXiv:2606.28277), v5 found 23 of 29 errors (79.3%),
against 15 for v1 and 13–14 for zero-shot frontier models; PAT reports 26 of 29. Lean
proved 230 claims and refuted 49 across the 26 papers; none of the 269 findings was judged
spurious. Details and caveats: `docs/math_verifier_v5_doc.md`, section 9.

## Where each stage lives

| stage | done by | code |
|---|---|---|
| 0 driver, token accounting | Python | `scripts/run_math_v5.py` |
| 0, 2, 3c, 4, 7, replay (mechanics) | Python | `scripts/math_v5_audit.py` (`init`, `claims-check`, `freeze`, `record-audit`, `scaffold`, `verify`, `report`, `replay`) |
| coverage check | Python | `scripts/math_coverage_check.py` |
| 1, 2, 3a, 5 | orchestrator | `.claude/skills/orchestrate-math-v5/SKILL.md` |
| 3b | adversary | `.claude/agents/math-v5-adversary.md` + `.claude/skills/verify-math-deep/SKILL.md` |
| 3c audit | statement auditor | `.claude/agents/math-v5-statement-auditor.md` + `.claude/skills/lean-statement-audit/` |
| 4 | prover | `.claude/agents/math-v5-prover.md` |
| 6 | cleanup | `.claude/agents/math-v5-cleanup.md` |
| models per role | config | `configs/math-v5-profiles.json` |
