# wittgenstein-arggraph

Beta implementation of `ArgumentGraphBetaPlan.md`: a typed, provenance-grounded
**argument graph** is extracted from a paper, every node and edge is routed to a
type-specific verification procedure, and the same agent that builds the graph
verifies it. SPOT is the evaluation substrate.

```
SPOT paper -> ingestion -> proposition extraction -> typed graph -> route assignment
           -> type-conditioned verification -> propagation + diagnosis
           -> graph.html / graph.lean / verification_report.{json,md} / SPOT predictions
```

## Quick start

```bash
pip install -e ".[dev,charts]"           # from wittgenstein-arggraph/
export PYTHONUTF8=1                      # Windows: cp1252 breaks UTF-8 papers otherwise

pytest tests -q                          # 13 offline tests, no model calls

python -m arggraph split                 # configs/splits/spot_{dev,test}.txt (18 / 44 papers)
python -m arggraph ingest                # canonical papers -> output/_ingest/
python -m arggraph run --backend mock --experiment dry --papers spot_0006 --runs 1 --models sonnet5

python -m arggraph run                   # the experiment in configs/experiment.yaml (resumable)
python -m arggraph evaluate              # judge + metrics -> results/<experiment>/
python -m arggraph lean-check [--project ../MATH_VERIFICATION/Paper]
python -m arggraph audit-sample          # CSV of graph judgments for human audit
```

Papers come from the repository's SPOT workspace (`../data/spot-workspace`, built by
`scripts/download_spot.py`). The workspace holds 68 SPOT rows = **62 distinct
manuscripts** (six carry two annotated errors and are merged into one paper with
two ground-truth errors).

## Agents

Every role is one non-interactive Claude Code session, so "Claude Code + Sonnet 5"
and "Claude Code + Opus 5" differ only in `--model` (`configs/models.yaml`):

```
claude -p --safe-mode --restricted --strict-mcp-config --tools Read,Glob,Grep,Write \
       --permission-mode acceptEdits --model <model> --output-format json --no-session-persistence
```

Each call runs in a throw-away directory under `~/.arggraph-sandbox` (override with
`ARGGRAPH_SANDBOX_DIR`) that contains only the files that role may see. `--restricted`
confines the file tools to that directory and removes code execution; `--safe-mode`
drops CLAUDE.md, skills, hooks, plugins and MCP servers. **Ground truth never enters a
sandbox**: it is read only by `evaluation/groundtruth.py`, for the split and the judge.

| Role | Stage | Implementation |
|---|---|---|
| `INGESTION_AGENT` | 1 | Deterministic (`ingestion/ingest.py`): SPOT already ships parsed markdown, so no model is needed |
| `PROPOSITION_AGENT` | 2 | `prompts/proposition_extraction.md` |
| `GRAPH_AGENT` | 3 | `prompts/graph_construction.md` |
| `ROUTER_AGENT` | 4 | `prompts/route_assignment.md` |
| `VERIFIER_AGENT` | 5 | one call per route batch, route-specific prompt (`prompts/*_verification.md`) |
| `DIAGNOSIS_AGENT` | 6 | deterministic propagation (`diagnosis/propagate.py`) + `prompts/diagnosis.md` |
| `AUDIT_AGENT` | all | Deterministic (`graph/validate.py`): schema, provenance, referential integrity, quality guards |

Structured output is validated after every call; a rejected output is retried with the
validator's complaints (up to 3 attempts). A subscription usage limit pauses and retries
the same call instead of failing the paper.

## Conditions

| Condition | What the verifier sees | Calls |
|---|---|---|
| `DIRECT` | Full paper text + figures | 1 |
| `GRAPH_ONLY` | Typed graph (quotes, statements, types, relations); no paper, no figures | 1 |
| `GRAPH_PLUS_EVIDENCE` | Typed graph + verbatim excerpts around every node + linked figures/tables/equations | 1 |
| `GRAPH_PLUS_TYPE_ROUTING` | Routed graph; each route batch verified with its own prompt and evidence; verdicts propagated; diagnosis ranks errors | 1 per route batch + 1 |

All four emit the same prediction schema (at most 6 ranked errors, each with category,
location, description, confidence) and share one task definition
(`prompts/task_definition.md`). The three graph conditions reuse the **same** graph, built
once per (paper, model, run).

## Outputs

```
output/_ingest/<paper_id>/{paper.json, paper.txt, figures/}
output/<experiment>/<model>/run<k>/<paper_id>/
    graph_built.json                       typed + routed + audited graph (unverified)
    DIRECT/ GRAPH_ONLY/ GRAPH_PLUS_EVIDENCE/   predictions.json (+ judge.json after evaluate)
    GRAPH_PLUS_TYPE_ROUTING/
        graph.json                         verified graph
        graph.html                         interactive view (Cytoscape.js, pinned CDN)
        graph.lean                         logical skeleton, core Lean 4, compiles
        formal_candidates.lean             `sorry`-marked candidate statements (Mathlib)
        verification_report.{json,md}
        predictions.json
    traces/                                one JSON per agent call: prompt hash, cost, latency, output
    manifest.json                          model, CLI version, prompt hashes, artifact hashes
results/<experiment>/{results.md, metrics.json, summary.csv, per_paper.csv, conditions.png}
```

Character offsets refer to the canonical text (`paper.txt`: the manuscript with each
embedded image replaced by a `[[FIGURE F001 | file: …]]` placeholder). Agents return
verbatim quotes; offsets are resolved deterministically and each span records whether
the match was `exact`, `normalised`, `fuzzy` or `unresolved`.

## Metrics

`arggraph evaluate` aligns predictions with SPOT annotations using an LLM judge
(`prompts/judge.md`, cached per paper and condition) and reports, as mean ± std over runs:
paper-level detection, error recall, precision, localisation accuracy, category accuracy,
per-category recall, confidence calibration (ECE, Brier), cost and latency per paper; and
per graph: schema validity, provenance coverage, referential integrity, guard violations,
route/type consistency, share of not-machine-verifiable items, unsupported-edge share and
formalisation attempt rate.

A run is scored only on papers where all requested conditions produced output, so the
conditions are always compared on the same papers (`--include-partial` lifts this).

## Deviations from the plan, and why

- **SPOT size.** The plan cites 83 papers / 91 errors; the workspace in this repository
  has 62 manuscripts / 68 errors. The split is 18 dev / 44 test.
- **No seeds.** `claude -p` exposes neither seed nor temperature. Repetitions are
  independent samples indexed by `run_index`; the manifest records this.
- **No code execution in the verifier.** Tools are fixed to Read/Glob/Grep/Write for every
  role and condition, which keeps the sandbox closed. Symbolic and numerical checking is
  therefore done by reasoning; Lean candidates are compiled offline by `lean-check`.
- **Literature route is citation-grounded only** (no retrieval), as scoped by the plan.
- **Human audit agreement and the gold graph set** need human annotators; `audit-sample`
  produces the sample, the agreement number is not computed here.
- **Repository layout.** The package lives at `src/arggraph/` (not bare `src/`) so it does
  not collide with the parent repository's `src` package; SPOT stays in the parent
  `data/spot-workspace` rather than being copied to `data/spot/`.
