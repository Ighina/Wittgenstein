Below is a credible **beta development plan** designed to be handed to a coding agent. It treats SPOT as the evaluation substrate, builds a typed argument graph as the intermediate representation, and uses the same agent both to construct the graph and to perform type-conditioned verification as the first baseline.

SPOT is a strong initial choice because it contains 83 real, self-contained papers with 91 author-confirmed or retraction-linked errors across six categories; its errors include equation/proof failures, figure duplication, data inconsistency, statistical reporting, reagent identity, and experimental-setup problems.  That heterogeneity is useful: it prevents the system from being evaluated only as a mathematical theorem prover. [llms-in-science.github](https://llms-in-science.github.io/spot/)

## Research objective

**Hypothesis.** Constructing an explicit typed premise–conclusion graph before verification improves error identification on SPOT relative to a direct whole-paper error-detection agent, because the graph forces the agent to separate proposition extraction, inferential role, dependency structure, and verification strategy.

The beta does **not** claim to prove or falsify every scientific claim. Its measurable target is narrower: identify, localise, and explain errors that are detectable from the manuscript, while producing an auditable graph of the paper’s argument structure.

SPOT is appropriate because its errors are designed to be identifiable from the manuscript itself, and its annotations include section, figure, equation, or table references. [llms-in-science.github](https://llms-in-science.github.io/spot/)

## Scope for beta

### In scope

- One input paper per run, represented as interleaved text, images, tables, equations, and references.
- Extraction of a typed argument graph.
- Type-aware verification of individual propositions and relations.
- Error localisation at the level of sentence, equation, figure, table, or graph node.
- HTML interactive visualisation.
- Machine-readable graph export.
- Lean-compatible logical skeleton for the formal subset.
- Agent-generated verification statuses and rationales.
- Comparison of graph-mediated verification against direct paper-level error detection.

### Out of scope for beta

- Fully automatic formal proof search for arbitrary mathematical claims.
- Reproduction of experiments or re-running external code.
- Definitive truth adjudication for contested empirical claims.
- Full-paper higher-order-logic formalisation.
- Cross-paper literature verification beyond citation-grounded checks.
- Automatic correction or rewriting of papers.

These exclusions are necessary because formal autoformalization remains difficult and context-dependent, while SPOT includes non-mathematical error classes that require evidence, consistency, and procedural checks rather than proof. [github](https://github.com/jjakimoto/research-issues/issues/1116)

## System architecture

```text
SPOT paper
   |
   v
Ingestion & multimodal normalisation
   |
   v
Proposition extraction
   |
   v
Typed argument-graph construction
   |
   v
Verification-plan assignment
   |
   v
Type-conditioned verification
   |
   v
Error diagnosis & graph propagation
   |
   +--> Interactive HTML graph
   +--> Lean logical skeleton
   +--> Verification report / SPOT prediction
```

The central design principle is that the graph is the **control structure**, not merely a visualisation. Each node and edge carries a verification route, and the agent must justify why that route is appropriate.

## Input specification

For each SPOT paper, the coding agent should ingest:

- Full PDF-derived text, preserving section hierarchy.
- Equations in LaTeX or OCR-extracted form, with stable IDs.
- Figures and captions, with image references.
- Tables, preferably extracted structurally where possible.
- References and in-text citations.
- SPOT metadata: paper ID, error category, error location, and human/author validation status, used only for evaluation and never supplied to the graph-construction agent.

SPOT papers average roughly 12,887 tokens and 18 images, so the beta should support long-context multimodal input and explicit artifact references rather than treating the paper as plain text. [onelineai](https://onelineai.com/blog-research/when-ai-co-scientist-fail-spot-en)

## Graph schema

The graph should be stored as JSON with a stable schema, then rendered to HTML and exported to Lean.

### Node schema

```json
{
  "node_id": "N017",
  "paper_id": "spot_012",
  "span": {
    "section": "3.2",
    "start_char": 48211,
    "end_char": 48590,
    "quote": "Under Assumption 1, the estimator is unbiased."
  },
  "proposition_type": "THEORETICAL_CLAIM",
  "modality": "ASSERTED",
  "formalisation_status": "NOT_FORMALISED",
  "verification_route": "MATHEMATICAL_DEDUCTION",
  "dependencies": ["N012", "N015"],
  "candidate_error": false,
  "error_category": null,
  "confidence": 0.72,
  "rationale": "Conditional theoretical result dependent on assumptions A1-A3."
}
```

### Edge schema

```json
{
  "edge_id": "E042",
  "source": "N012",
  "target": "N017",
  "relation_type": "SUPPORTS",
  "logical_role": "PREMISE",
  "verification_route": "MATHEMATICAL_DEDUCTION",
  "status": "UNVERIFIED",
  "verdict": null,
  "confidence": 0.65,
  "rationale": "Assumption A1 is used in the derivation of unbiasedness."
}
```

## Proposition types

These types should be grounded in scientific argument-mining and argumentation literature, but adapted for AI/ML papers. Scientific argument mining has established that discourse roles can help identify argumentative components and support relations. [link.springer](https://link.springer.com/chapter/10.1007/978-3-030-23281-8_15)

| Type | Meaning | Typical AI/ML examples | Primary verification route |
|---|---|---|---|
| `DEFINITION` | Establishes a concept, notation, metric, or formal object | “A model is calibrated if…” | Consistency and formal specification |
| `ASSUMPTION` | A condition taken as given for an inference | “Assume IID training samples.” | Explicitness, consistency, domain plausibility |
| `BACKGROUND_FACT` | External factual or literature-based premise | “Transformers capture long-range dependencies.” | Retrieval plus NLI |
| `METHODOLOGICAL_CLAIM` | Claim about an experimental design or procedure | “The evaluation prevents test-set leakage.” | Protocol/code inspection, rubric |
| `EMPIRICAL_OBSERVATION` | Direct reported measurement or result | “Accuracy is 78.2% on benchmark X.” | Table/figure extraction, arithmetic |
| `STATISTICAL_CLAIM` | Claim involving uncertainty, significance, or comparison | “The improvement is statistically significant.” | Statistical recomputation or reporting audit |
| `THEORETICAL_CLAIM` | Mathematical or formal result | “The estimator has variance O(1/n).” | Mathematical deduction |
| `CAUSAL_CLAIM` | Claim that an intervention produces an effect | “Regularisation causes improved OOD robustness.” | Causal inference assessment |
| `INTERPRETATION` | Author’s explanation of a result | “The gain is due to better feature alignment.” | Plausibility, alternative-explanation analysis |
| `SCOPE_CONDITION` | Limits validity of a claim | “This holds for IID classification data.” | Applicability and consistency |
| `CONCLUSION` | Main result or takeaway | “Method M improves robustness.” | Downstream support assessment |

The taxonomy deliberately separates **what is claimed** from **how it may be checked**. A proposition may be a valid empirical observation but an invalid basis for a broad causal conclusion.

## Relation types

The beta should use a small, auditable relation set. Argument-mining research commonly distinguishes support and attack, while undercuts are naturally modelled as attacks targeting the support relation itself rather than the claim or premise directly. [aclanthology](https://aclanthology.org/2024.argmining-1.6.pdf)

| Relation | Meaning | Example in an AI/ML paper | Verification route |
|---|---|---|---|
| `SUPPORTS` | Source provides direct evidence or justification for target | Benchmark result supports performance claim | Evidence/NLI or computation |
| `ENTAILS` | Target follows deductively from source plus implicit/explicit context | Lemma implies theorem | Mathematical deduction |
| `DEPENDS_ON` | Target cannot be assessed without source | Theorem depends on Assumption 1 | Dependency audit |
| `EVIDENCED_BY` | Empirical result grounds a claim | Table 2 evidences accuracy claim | Table/figure verification |
| `CONTRADICTS` | Source and target cannot both hold under the same interpretation | Reported values conflict across sections | Consistency check |
| `UNDERCUTS` | Source challenges the inferential link, not necessarily either endpoint | “The improvement disappears after fixing a data leak.” | Methodological audit |
| `QUALIFIES` | Source restricts the scope or strength of target | “Only under IID data.” | Scope/applicability check |
| `INSTANTIATES` | Source is a concrete instance of a general target | CIFAR-10 result instantiates robustness claim | Experimental grounding |
| `GENERALISES` | Target extends source beyond its directly tested setting | One benchmark result generalises to all domains | Generalisation-risk assessment |
| `FORMALISES` | Source is a formal representation of target | Equation 4 formalises the proposed objective | Symbolic consistency |
| `CAUSES` | Source is claimed to produce target | “More data causes better accuracy.” | Causal inference assessment |

### Important caveat

Do **not** let the agent use `ENTAILS` for ordinary empirical support. Empirical evidence may support a claim without entailing it. This distinction follows the argumentation literature, where factual entailment can ground support while factual contradiction or conflict can ground attack. [direct.mit](https://direct.mit.edu/tacl/article/doi/10.1162/tacl_a_00394/106790/Classifying-Argumentative-Relations-Using-Logical)

For AI/ML papers, the highest-value distinction is likely:

- `EVIDENCED_BY`: “Table 2 shows a 5-point gain.”
- `SUPPORTS`: “The gain supports the robustness hypothesis.”
- `CAUSES`: “The regulariser caused the gain.”
- `GENERALISES`: “The gain will hold on unseen domains.”

Conflating these is a major source of false positives and false negatives.

## Verification routes

Each node and edge receives one primary route. The route is a **prompting and tool-selection constraint**, not a final truth label.

| Route | What the agent must do | Appropriate SPOT error classes |
|---|---|---|
| `MATHEMATICAL_DEDUCTION` | Identify definitions, assumptions, derivation steps, and attempted proof; attempt formalisation or symbolic checking | Equation/proof errors |
| `NUMERICAL_CONSISTENCY` | Re-extract numbers and check arithmetic, units, totals, and cross-references | Data inconsistency |
| `STATISTICAL_AUDIT` | Check reported statistics, confidence intervals, significance claims, sample sizes, and comparison logic | Statistical-reporting errors |
| `FIGURE_TABLE_CONSISTENCY` | Compare figures, captions, tables, and textual claims | Figure duplication, data inconsistency |
| `EXPERIMENTAL_PROTOCOL_AUDIT` | Check whether the stated procedure supports the claimed result | Experimental-setup errors |
| `LITERATURE_GROUNDED_CHECK` | Retrieve and assess external support for a factual premise | Background factual errors |
| `DEFENSIBLE_INFERENCE` | Assess whether the stated premises warrant the conclusion, including exceptions and scope | Overclaiming, flawed inference |
| `CAUSAL_INFERENCE_AUDIT` | Check confounding, intervention, counterfactual reasoning, and generalisation | Overclaimed causal claims |
| `HUMAN_REVIEW_REQUIRED` | Flag claims that cannot be reliably assessed automatically | Reagent identity, domain-specific experimental setup |

SPOT’s error distribution makes this routing essential: 37 equation/proof errors, 27 figure-duplication errors, 18 data-inconsistency errors, 4 statistical-reporting errors, 3 reagent-identity errors, and 2 experimental-setup errors are reported in the benchmark. [github](https://github.com/jjakimoto/research-issues/issues/1116)

## Agent design

### Model configuration

Use an agent-based setup with two comparable configurations:

1. **Claude Code + Sonnet 5**
2. **Claude Code + Opus 5**

Keep the agent scaffold, prompts, tools, and evaluation fixed across configurations. Later, extend the same interface to Codex/GPT models and open-source agentic frameworks.

The agent should be stateless between papers except for reusable caches, and every run should write a complete run manifest: model, prompt hashes, tool calls, timestamps, random seeds where applicable, and output artifact hashes.

### Agent roles

Use separate agent roles rather than one monolithic prompt.

| Role | Responsibility |
|---|---|
| `INGESTION_AGENT` | Parse PDF, preserve sections, equations, figures, tables, and references |
| `PROPOSITION_AGENT` | Extract proposition candidates and assign typed metadata |
| `GRAPH_AGENT` | Construct nodes, edges, dependencies, and relation types |
| `ROUTER_AGENT` | Assign verification routes and detect missing evidence |
| `VERIFIER_AGENT` | Execute type-conditioned verification |
| `DIAGNOSIS_AGENT` | Propagate verdicts, identify likely errors, and generate explanations |
| `AUDIT_AGENT` | Check schema validity, provenance, contradiction handling, and unsupported claims |

This separation is important because a single prompt that simultaneously extracts, classifies, verifies, and diagnoses tends to produce plausible but weakly grounded narratives.

## Pipeline stages

### Stage 1: Ingestion

The ingestion agent produces a canonical paper representation:

```json
{
  "paper_id": "spot_012",
  "sections": [],
  "equations": [],
  "figures": [],
  "tables": [],
  "citations": [],
  "raw_text_spans": []
}
```

Requirements:

- Preserve exact quotations and character offsets.
- Assign stable IDs to every equation, figure, table, and section.
- Extract image-level metadata and captions.
- Do not discard failed OCR; mark it as low-confidence.
- Retain cross-references such as “see Eq. 4” or “as shown in Figure 3.”

### Stage 2: Proposition extraction

For each candidate proposition, extract:

- Exact source span.
- Proposition type.
- Modality.
- Formalisation candidate, if applicable.
- Dependencies on equations, figures, tables, definitions, and assumptions.
- Confidence and uncertainty rationale.

The agent should extract **propositions**, not merely sentences. A sentence may contain several claims; conversely, a claim may span multiple sentences.

### Stage 3: Graph construction

The graph agent creates a directed graph with:

- Nodes as typed propositions.
- Edges as typed argumentative or logical relations.
- Explicit dependency links.
- Provenance for every node and edge.
- A `verification_route` for every node and edge.
- A `missing_context` field when the paper does not provide enough information.

The graph should include both local argument structure and document-level dependencies. For example, a theorem may depend on a definition in Section 2, an assumption in Section 3, and an empirical claim in Section 5.

### Stage 4: Verification-plan assignment

For every node and edge, the router assigns:

```json
{
  "verification_route": "MATHEMATICAL_DEDUCTION",
  "required_inputs": ["Eq. 4", "Assumption A1", "Definition 2"],
  "expected_output": "VALID / INVALID / UNDETERMINED",
  "tool_candidates": ["symbolic_checker", "lean_skeleton", "llm_reasoner"],
  "risk_notes": []
}
```

The router must distinguish:

- `VERIFIABLE_FROM_MANUSCRIPT`
- `VERIFIABLE_WITH_EXTERNAL_EVIDENCE`
- `VERIFIABLE_ONLY_WITH_CODE_OR_DATA`
- `NOT_MACHINE_VERIFIABLE`

### Stage 5: Type-conditioned verification

This is the first baseline. The same agent receives the graph node or edge plus its assigned verification route, and produces a structured verdict.

For example, for a `THEORETICAL_CLAIM` node:

```json
{
  "node_id": "N017",
  "verification_route": "MATHEMATICAL_DEDUCTION",
  "status": "VERIFIED",
  "verdict": "VALID_CONDITIONAL",
  "conditions": ["Assumption A1", "Definition 2"],
  "formalisation_attempted": true,
  "lean_skeleton_id": "L004",
  "error_likelihood": 0.08,
  "rationale": "The derivation follows from A1 and Definition 2, subject to the stated regularity conditions."
}
```

For an empirical edge:

```json
{
  "edge_id": "E042",
  "verification_route": "NUMERICAL_CONSISTENCY",
  "status": "FAILED",
  "verdict": "INCONSISTENT",
  "error_likelihood": 0.91,
  "rationale": "Table 2 reports 78.2%, while Section 5.1 states 72.4% for the same configuration."
}
```

The agent must never output a bare `true/false`. It must output a typed status.

### Stage 6: Error diagnosis

The diagnosis agent propagates local verdicts through the graph:

- A failed mathematical premise marks dependent theorems as conditional or unsupported.
- A numerical inconsistency marks dependent empirical claims as suspect.
- A methodological undercut weakens downstream causal conclusions.
- A contradiction triggers a reconciliation attempt and, if unresolved, flags an error candidate.
- An unsupported generalisation is flagged separately from a false local observation.

The final output should include a ranked list of likely SPOT errors, each with:

- Error category prediction.
- Localisation.
- Graph nodes and edges involved.
- Verification route.
- Evidence and rationale.
- Confidence.
- Minimal repair or clarification needed.

## Required outputs

For every SPOT paper, the system must generate three artefacts.

### 1. Interactive HTML graph

Generate a self-contained HTML file, for example:

```text
output/spot_012/graph.html
```

Requirements:

- Interactive node-edge graph, preferably using Cytoscape.js, D3, or ECharts.
- Colour-code proposition types.
- Colour-code relation types.
- Colour-code verification status: unverified, supported, conditional, inconsistent, failed, contradicted, human-review-required.
- Clicking a node opens:
  - Exact quotation.
  - Section and offsets.
  - Proposition type.
  - Verification route.
  - Verification rationale.
  - Linked equations, figures, tables, and citations.
- Clicking an edge opens:
  - Source and target quotations.
  - Relation type.
  - Logical role.
  - Verification route.
  - Verdict and rationale.
- Include a filterable error panel listing predicted SPOT errors.
- Include an export button for JSON and CSV.

The HTML should be readable without a server, but may load JavaScript libraries from a local `assets/` directory or a pinned CDN.

### 2. Lean logical skeleton

Generate:

```text
output/spot_012/graph.lean
```

This is **not** required to compile as a complete proof of the paper. It is a structured, inspectable logical skeleton.

Example:

```lean
-- SPOT paper: spot_012
-- Graph export: generated by argument-graph pipeline v0.1

structure Proposition where
  id : String
  proposition_type : String
  text : String
  verification_route : String
  status : String

structure Relation where
  id : String
  source : String
  target : String
  relation_type : String
  verification_route : String
  status : String

def N012 : Proposition :=
  { id := "N012"
  , proposition_type := "ASSUMPTION"
  , text := "Assume training samples are independently and identically distributed."
  , verification_route := "ASSUMPTION_AUDIT"
  , status := "ASSUMED" }

def N017 : Proposition :=
  { id := "N017"
  , proposition_type := "THEORETICAL_CLAIM"
  , text := "Under Assumption 1, the estimator is unbiased."
  , verification_route := "MATHEMATICAL_DEDUCTION"
  , status := "UNVERIFIED" }

def E042 : Relation :=
  { id := "E042"
  , source := "N012"
  , target := "N017"
  , relation_type := "DEPENDS_ON"
  , verification_route := "MATHEMATICAL_DEDUCTION"
  , status := "UNVERIFIED" }
```

For mathematical nodes, optionally generate a second Lean file:

```text
output/spot_012/formal_candidates.lean
```

This file contains candidate definitions, assumptions, theorem statements, and `sorry`-marked proof obligations. Truth values and proof status remain external to the graph skeleton; the graph records whether formalisation was attempted, succeeded, or failed.

This design follows the autoformalization literature, where natural-language mathematical statements are decomposed into premises and conclusions before formalisation and proof. 

### 3. Verification report

Generate:

```text
output/spot_012/verification_report.json
output/spot_012/verification_report.md
```

The JSON should contain:

- Paper metadata.
- Full graph.
- Verification statuses.
- Error predictions.
- Confidence scores.
- Tool traces.
- Prompt/model metadata.
- Evaluation-only SPOT ground truth, clearly separated from model outputs.

The Markdown report should contain:

- Executive error summary.
- Ranked error candidates.
- Graph statistics.
- Verification-route distribution.
- Nodes and edges requiring human review.
- Formalisation attempts and failures.
- Limitations and unresolved ambiguities.

## Baselines

Run at least four conditions on the same SPOT subset.

| Condition | Input to verifier | Purpose |
|---|---|---|
| `DIRECT` | Full paper, direct instruction to find errors | Primary baseline |
| `GRAPH_ONLY` | Typed graph, no original paper | Tests whether structure alone helps |
| `GRAPH_PLUS_EVIDENCE` | Typed graph plus linked evidence spans | Main proposed system |
| `GRAPH_PLUS_TYPE_ROUTING` | Typed graph, evidence, and type-specific verification prompts | Full beta system |

The central comparison is:

```text
GRAPH_PLUS_TYPE_ROUTING vs DIRECT
```

Report both error detection and localisation performance.

## Evaluation

### Primary metrics

- Paper-level error detection: whether at least one true error is identified.
- Error recall: proportion of SPOT errors identified.
- Error precision: proportion of predicted errors that match ground truth.
- Localisation accuracy: correct section, equation, figure, table, or span.
- Category accuracy: correct SPOT error category.
- Graph validity: schema compliance, provenance coverage, and referential integrity.
- Verification-route accuracy: whether the assigned route is appropriate for the proposition/relation type.
- Human audit agreement: agreement between graph judgments and expert review on a sample.

### Secondary metrics

- Number of spurious graph nodes and edges.
- Proportion of unsupported edges.
- Proportion of nodes marked `NOT_MACHINE_VERIFIABLE`.
- Formalisation attempt rate and compile rate for mathematical candidates.
- Calibration of confidence scores.
- Cost and latency per paper.

### Evaluation protocol

Use a stratified split of SPOT:

- Development set: 15–20 papers.
- Held-out test set: remaining papers.
- Ensure all six error categories appear in both splits where possible.
- Never expose ground-truth error locations or categories to the graph-construction or verification agents.
- Run each condition at least three times with different seeds or sampling temperatures, if supported.
- Report mean, standard deviation, and per-category breakdown.

SPOT’s relatively small size—83 papers and 91 errors—means the beta should emphasise transparent per-category analysis rather than claiming a single aggregate state-of-the-art number. [llms-in-science.github](https://llms-in-science.github.io/spot/)

## Development milestones

### Milestone 1: Data and schema

**Duration:** 1–2 weeks.

- Obtain and parse SPOT.
- Build canonical paper representation.
- Define JSON schema and validation tests.
- Create a small manual gold set of 10–15 papers with graph annotations.
- Implement HTML rendering and Lean export.

**Deliverables:** schema, parser, validator, visualiser, sample graphs.

### Milestone 2: Graph construction MVP

**Duration:** 2–3 weeks.

- Implement proposition extraction.
- Implement typed graph construction.
- Implement relation classification.
- Implement verification-route assignment.
- Run on development papers.
- Manually audit graph quality.

**Deliverables:** graph builder, HTML output, Lean skeleton, initial error candidates.

### Milestone 3: Type-conditioned verification

**Duration:** 2–3 weeks.

- Implement route-specific verifier prompts.
- Implement numerical, figure/table, statistical, protocol, literature, and defeasible-inference checks.
- Implement Lean skeleton generation for mathematical candidates.
- Implement verdict propagation.
- Produce final verification reports.

**Deliverables:** full pipeline, verification reports, error predictions.

### Milestone 4: Baseline comparison

**Duration:** 2 weeks.

- Implement direct error-detection baseline.
- Run all four conditions.
- Compute metrics.
- Perform error analysis by SPOT category.
- Identify whether graph construction helps, hurts, or is neutral.

**Deliverables:** results tables, charts, failure analysis.

### Milestone 5: Human audit and revision

**Duration:** 2–3 weeks.

- Audit a stratified sample of graphs and verdicts.
- Measure inter-annotator agreement where feasible.
- Revise taxonomy and prompts.
- Re-run the pipeline.
- Prepare a beta technical report.

**Deliverables:** audited subset, revised guidelines, final beta report.

## Coding-agent implementation brief

The coding agent should create the following repository layout:

```text
wittgenstein-arggraph/
  README.md
  pyproject.toml
  configs/
    models.yaml
    prompts/
  src/
    ingestion/
    extraction/
    graph/
    routing/
    verification/
    diagnosis/
    export/
    evaluation/
  data/
    spot/
    gold/
  prompts/
    proposition_extraction.md
    graph_construction.md
    route_assignment.md
    mathematical_verification.md
    numerical_verification.md
    statistical_verification.md
    protocol_verification.md
    literature_verification.md
    defeasible_verification.md
  output/
    spot_012/
      graph.json
      graph.html
      graph.lean
      formal_candidates.lean
      verification_report.json
      verification_report.md
  tests/
```

The agent should implement:

- PDF parsing and multimodal artifact extraction.
- JSON Schema validation.
- Graph construction and cycle/dependency checks.
- HTML graph rendering.
- Lean export.
- Agent orchestration with retries and structured-output parsing.
- Verification routing.
- Evaluation scripts.
- Run manifests and reproducibility logs.

## Quality guards

Require the agent to enforce these rules:

- Every node must have a non-empty source span.
- Every edge must have a source and target node.
- Every node and edge must have a verification route.
- `ENTAILS` may only be used when the agent supplies a formal or explicitly logical justification.
- `CAUSES` requires an explicit causal claim or intervention in the source text.
- A numerical claim must link to a table, figure, equation, or quoted result.
- A contradiction must identify the conflicting spans.
- An error prediction must identify at least one graph node or edge.
- A `HUMAN_REVIEW_REQUIRED` status must explain what additional information is needed.
- The system must never treat absence of verification as proof of correctness.

## Expected failure modes

| Failure mode | Mitigation |
|---|---|
| Over-segmentation into trivial claims | Merge related propositions; require argumentative or inferential role |
| Under-segmentation of compound claims | Decompose conditional, comparative, and causal claims |
| False `ENTAILS` edges | Require derivation trace or formal candidate |
| Fabricated dependencies | Require span-level provenance |
| LLM confidently verifies bad mathematics | Use Lean skeleton and symbolic checks where possible; mark unresolved cases |
| Graph becomes too large | Prioritise claims connected to results, theorems, tables, figures, and conclusions |
| Error detection becomes vague | Require localisation and category prediction |
| Evaluation contamination | Keep SPOT annotations out of all generation prompts |

## Success criteria for beta

The beta succeeds if it demonstrates at least one of the following:

1. `GRAPH_PLUS_TYPE_ROUTING` improves error recall or localisation over `DIRECT` on the held-out SPOT subset.
2. The graph improves error explanation quality, even if aggregate detection metrics are similar.
3. The typed routing reduces category-confused errors, especially separating mathematical, numerical, statistical, and methodological failures.
4. The system produces auditable graphs in which humans can trace an error from source text to proposition, relation, verification route, and final diagnosis.

A realistic beta result may be that the graph improves **localisation and explanation** more than raw detection. That would still be valuable, because SPOT evaluates whether models can find significant errors in complete manuscripts, and its errors span formal, visual, numerical, statistical, and experimental categories. [llms-in-science.github](https://llms-in-science.github.io/spot/)

## Positioning

The defensible contribution is not “we built an LLM that verifies papers.” It is:

> **A typed, provenance-grounded argument-graph representation that routes scientific propositions and inferential relations to heterogeneous verification procedures, improving the identifiability and explainability of manuscript errors.**

That framing is supported by the existing argument-mining, argumentation, claim-verification, and autoformalization literatures, while leaving room for a genuinely new integration aimed at full-paper error identification. [direct.mit](https://direct.mit.edu/tacl/article/doi/10.1162/tacl_a_00394/106790/Classifying-Argumentative-Relations-Using-Logical)