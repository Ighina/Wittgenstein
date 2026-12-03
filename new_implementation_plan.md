Armstrong’s workflow is directly reusable, but for SPOT-style papers you should **not** aim to formalize the whole 4-page paper. Use Lean as a *claim-level verification engine*: extract the paper’s mathematical assertions, formalize the ones that are well-posed and non-vacuous, then prove, refute, or explicitly mark them as unformalizable. SPOT itself is a benchmark of 83 published papers with 91 author-confirmed or retraction-linked errors, so the target is error discovery and faithful claim checking—not a complete research-paper formalization. [arxiv](https://arxiv.org/pdf/2505.11855v1.pdf)

## What changes for ML papers

| Armstrong’s setting | Your SPOT-style setting |
|---|---|
| One major theorem, often with a long technical proof | Many small, heterogeneous claims: lemmas, equations, inequalities, derivations, complexity bounds, algorithmic guarantees |
| Formalize the complete proof dependency graph | Formalize the **mathematical core**; skip vague claims, empirical claims, and underspecified definitions |
| Large Lean project, hundreds of thousands of LOC | Small, modular Lean project; likely tens to a few hundred lines per verified claim |
| “All nodes PROVED” is the success condition | Success is a **verified audit report**: each claim is proved, refuted, unformalizable, or dependent on unstated assumptions |
| Human approves theorem statements | Human approves claim extraction, assumptions, definitions, and the mapping from paper notation to Lean (optional) |

The main risk is not proving a false theorem in Lean; it is proving a **vacuous or mistranslated** version of the paper’s claim. Lean can certify only the statement you wrote, so statement auditing matters more than proof automation. This is consistent with known Lean-benchmark issues, where audits have found counterexamples, vacuous theorems, and unsound axioms. [proceedings.mlr](https://proceedings.mlr.press/v306/ammanamanchi26a.html)

## Recommended pipeline

### 1. Build a claim inventory first

Give the agent the PDF, LaTeX source if available, and any appendix. Ask it to produce a structured `claims.md` before writing any Lean.

For each mathematical assertion, record:

- `claim_id`, exact paper location, and verbatim statement
- Type: theorem, lemma, proposition, equation, inequality, derivation, complexity bound, algorithm guarantee
- Formalizable: yes / partially / no
- Assumptions and implicit regularity conditions
- Definitions it depends on
- Proof strategy and cited results
- Verification target: Lean proof, numerical counterexample search, symbolic check, code-level test, or human judgment (use sparsely)
- Error potential: notation mismatch, missing assumption, wrong constant, dimension error, off-by-one, vacuous quantifier, incorrect cited lemma

For a 4-page ML paper, I would expect roughly 5–30 atomic claims, not one monolithic formalization target.

### 2. Use Armstrong’s skills selectively

Install (the git repo with instructions to install is in LeanAutoformalizationSkills folder in this directory) and use his orchestration, dependency-graph, statement-freezing, audit, elaboration-test, and dead-code-cleanup skills, but override the “formalize the paper” objective with a **claim-audit objective**.

A suitable initial prompt:

```text
You are the orchestrator for a Lean-based mathematical audit of a short ML paper.

Goal: verify the mathematical claims in sources/paper.pdf, not formalize the entire paper.

1. Extract every mathematical claim into claims.md:
   - theorem/lemma/proposition/equation/inequality/derivation/complexity claim
   - exact statement, assumptions, definitions, dependencies, and paper location
   - classify as FORMALIZABLE, PARTIALLY FORMALIZABLE, or NOT FORMALIZABLE
   - identify implicit assumptions, ambiguity, notation conflicts, and possible vacuity

2. For each FORMALIZABLE claim, create a separate Lean module and a frozen statement.
   Do not merge unrelated claims into one theorem.

3. Prefer Mathlib definitions where possible. If the paper uses a nonstandard
   definition, define it explicitly and document the translation.

4. For each claim, produce one of:
   - PROVED: Lean proof compiles and statement is faithful
   - REFUTED: provide a Lean counterexample or a precise reason the claim is false
   - ASSUMPTION-GAP: identify the missing/ambiguous hypothesis
   - NOT FORMALIZABLE: explain why in concrete terms

5. Use subagents for proof search, but require an independent auditor to check:
   - statement faithfulness to the paper
   - non-vacuity
   - assumptions
   - notation translation
   - whether the claimed proof actually establishes the stated result

Before creating Lean statements, present claims.md and the proposed statement
translations for my approval. Do not begin proof search until I approve them.
```

This preserves Armstrong’s strongest idea: **freeze statements before proving them**, then have a separate agent re-audit each statement against the source. [scottnarmstrong](https://www.scottnarmstrong.com/2026/10/autoformalization-is-now-very-easy/#comments)

Remember, that since our pipeline is automatic, this prompt will need to be sent to claude code from a python script and the source paper location and name will change according to the input argument.

## Use Lean where it pays off

For SPOT-like ML papers, Lean is most valuable for claims with precise mathematical content:

- Generalization or sample-complexity bounds
- Concentration, martingale, and probability inequalities
- Optimization and convergence guarantees
- Loss, regularization, or objective-function identities
- Matrix, spectral-norm, and linear-algebra inequalities
- Asymptotic claims with explicitly stated constants and rates
- Correctness conditions for algorithms or update rules
- Lemma chains supporting a headline theorem

It is less valuable, at least initially, for claims such as “this method performs better,” “the proof is intuitive,” or an empirical result. Those should be routed to code execution, reproduction, citation checking, and reviewer-style analysis rather than Lean.

## Add non-Lean checks

A practical SPOT auditor should have several verification channels, because many ML-paper errors live outside a clean theorem statement.

| Channel | Best for | Output |
|---|---|---|
| Lean | Precise inequalities, bounds, identities, lemma chains | Machine-checked proof or refutation |
| Python/SymPy | Closed-form algebra, derivatives, small cases, numeric counterexamples | Counterexample or consistency check |
| Code execution | Algorithm pseudocode, complexity, update rules, small instances | Runtime behavior and implementation mismatch |
| Citation audit | “By [X]” and “standard result” claims | Missing hypothesis, misquoted theorem, wrong attribution |
| Notation audit | Definitions, dimensions, quantifiers, implicit assumptions | Ambiguity report |
| Human review | Research framing, significance, empirical validity, under-specified assumptions | Final judgment |

For example, if a paper claims a generalization bound of the form \(R(f) \le \hat R(f) + C\sqrt{\log(1/\delta)/n}\), Lean can check the inequality under explicit assumptions on the loss, hypothesis class, and sampling model. But if the paper never defines the hypothesis class or sampling process, the right output is **ASSUMPTION-GAP**, not a Lean proof of a weakened statement.

## A Lean project layout

Use a small, reviewable structure:

```text
paper-audit/
  sources/
    paper.pdf
    paper.tex
  audit/
    claims.md
    assumptions.md
    notation.md
    findings.md
  lean/
    lakefile.toml
    lean-toolchain
    PaperAudit/
      Basic.lean
      Claims/
        Claim01_GeneralizationBound.lean
        Claim02_LossIdentity.lean
        Claim03_Convergence.lean
      Counterexamples/
        Claim04_Counterexample.lean
      Tests/
        NumericChecks.lean
  reports/
    verification_report.md
```

Each claim file should contain:

```lean
/-- Paper claim 3.2, translated from the notation in `audit/notation.md`.
Assumptions: bounded loss, i.i.d. samples, hypothesis class H. -/
theorem claim_3_2_generalization_bound
    (h_loss : BoundedLoss loss)
    (h_iid : IIDSamples samples)
    (h_H : HypothesisClass H) :
    True := by
  sorry
```

The `sorry` is temporary and must be removed only after the frozen statement has been independently checked. Armstrong’s system similarly permits sorries only for frozen, approved statements during proof construction. [scottnarmstrong](https://www.scottnarmstrong.com/2026/10/autoformalization-is-now-very-easy/#comments)

## How to run the agents

For a 4-page paper, I would use a much lighter configuration than Armstrong’s 12-subagent setup:

- One orchestrator: claim extraction, dependency graph, task assignment, report assembly.
- One statement auditor: checks the Lean statement against the paper, assumptions, and notation.
- One or two proof agents: attempt Lean proofs.
- One adversarial agent: searches for counterexamples, vacuity, missing hypotheses, and alternate readings.
- One cleanup agent: removes dead code, runs elaboration checks, and produces the final report.

You likely do **not** need tmux, a server, or massive parallel compilation for a single short paper. Use it only if you batch-audit many papers or need long unattended runs. Armstrong notes that parallel Lean compilation can saturate CPU and memory, so limiting concurrency is sensible even in his much larger projects. [scottnarmstrong](https://www.scottnarmstrong.com/2026/10/autoformalization-is-now-very-easy/#comments)

## Define the final output

Do not report “the paper is correct” merely because some Lean files compile. Produce a per-claim verdict:

```text
Claim 3.2 — Generalization bound
Status: PROVED
Lean: Claims/Claim03_GeneralizationBound.lean
Paper statement: faithful, with explicit assumptions added
Notes: The paper omits measurability of the loss; this was made explicit.

Claim 4.1 — Convergence rate
Status: ASSUMPTION-GAP
Reason: The claimed O(1/sqrt(T)) rate requires bounded gradients,
but the paper states this only for the convex case.

Claim 5.3 — Matrix inequality
Status: REFUTED
Evidence: Lean counterexample for d=2; the stated inequality fails
when A is not positive semidefinite.
```

Then add a paper-level summary:

```text
Mathematical audit:
- 18 claims identified
- 9 proved in Lean
- 2 refuted
- 4 assumption gaps
- 3 not formalizable without additional definitions
- 0 unresolved Lean compilation failures
```

FOR THE ABOVE OUTPUT STRUCTURE, HARMONIZE IT WITH THE ONE WE ALREADY HAVE IN OUR v1 FOR THE math-orchestration skill, so that it is back-compatible with what we have built so far. 

## Important guardrails

- **Do not let the agent silently strengthen assumptions.** Every added hypothesis must be listed as a deviation from the paper.
- **Do not accept a Lean proof of a different theorem.** The auditor must compare quantifiers, constants, directions of inequalities, and implicit regularity assumptions.
- **Treat “autoformalization is easy” as a claim-extraction problem.** The hard part in ML papers is often deciding what the authors actually mean, not getting Lean to compile.
- **Use counterexamples aggressively.** A failed proof attempt should trigger a search for a concrete counterexample before concluding that the claim is merely hard.
- **Keep provenance.** Every Lean theorem should cite the paper section, equation, and exact informal statement it represents.
- **Do not conflate formalizability with correctness.** A claim may be formalizable but false; it may also be true but too underspecified to formalize faithfully.

## Best first experiment

Pick one SPOT-style ML paper with a clear theorem or proposition—ideally a generalization bound, convergence result, or algebraic identity. Run the pipeline on **only that claim**, with:

1. A `claims.md` entry and notation table.
2. A frozen Lean statement.
3. A proof attempt.
4. An adversarial audit for vacuity and hidden assumptions.
5. A final verdict and, if needed, a SymPy/Python counterexample.

Once this works reliably, scale to all mathematical claims in the paper, then to a batch of SPOT papers. The useful adaptation of Armstrong’s method is therefore: **same statement-freezing and audit discipline, but with a much smaller proof graph and an explicit “prove / refute / assumption-gap / not formalizable” verdict for every claim.** His approach’s value lies in separating faithful formal statements from proof search, which is exactly the discipline needed for error detection in short ML papers. [arxiv](https://arxiv.org/pdf/2505.11855v1.pdf)

Also for this first experiment, optimize for budget (can we do better with smaller agents? How many tokens are used? Is everywhere important to use those tokens?)