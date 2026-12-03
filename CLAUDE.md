# CLAUDE.md

This file provides guidance to Claude Code when working with code in this repository.

---

## Project Overview

**Paperena Verification** — an automated scientific paper verification pipeline that
checks papers against a ground-truth dataset of human-annotated errors. Papers flow
through: parse → segment → verify → aggregate → evaluate → report.

## Build & Run Commands

```bash
# Install the package with dev dependencies
pip install -e ".[dev]"

# Optional: install unit-conversion support
pip install -e ".[units]"

# Run all tests (mock/offline — no API key needed)
pytest tests/ -v

# Run a specific test file
pytest tests/test_parser.py -v
pytest tests/test_verifiers.py -v

# Run with coverage
pytest tests/ --cov=src --cov-report=html

# Run integration tests only
pytest tests/test_integration.py -v
```

### CLI Commands

```bash
# Analyze the dataset schema
python main.py analyze

# Verify a single paper (mock LLM — no API key needed)
python main.py verify-one "2405.01133v3"

# Run the full pipeline on a subset
python main.py verify --max-papers 5

# Evaluate saved predictions
python main.py evaluate

# Uncertainty-driven orchestration
python main.py verify-one 2405.01133v3 --mode uncertainty

# Run with a real LLM provider
export DEEPSEEK_API_KEY="sk-..."
python main.py verify-one "2405.01133v3"
```

### Analysis Scripts

```bash
# Recall/cost sweep for uncertainty mode
python scripts/threshold_sweep.py 2405.01133v3 2402.10307v2

# Single-call baseline vs orchestrated pipeline
python scripts/baseline_comparison.py 2405.01133v3 2402.10307v2 --mode uncertainty
python scripts/baseline_comparison.py --provider mock          # offline dry run
```

## Architecture

Six independent layers, each in its own package under `src/`:

| Layer | Package | Key Files |
|-------|---------|-----------|
| **Parser** | `src/parser/` | `content_parser.py`, `location_parser.py`, `schema_analyzer.py` |
| **Segmentation** | `src/segmentation/` | `segmenter.py` |
| **Orchestration** | `src/orchestrator/` | `orchestrator.py`, `uncertainty_orchestrator.py`, `router.py` |
| **Verification** | `src/verifiers/` | `base.py`, `registry.py`, `math_verifier.py`, `vision_verifier.py`, `text_verifier.py`, `statistical_verifier.py`, `citation_verifier.py`, `triage_verifier.py` |
| **Evaluation** | `src/evaluation/` | `alignment.py`, `metrics.py`, `judge.py` |
| **Reporting** | `src/reporting/` | `reporter.py` |

All layers communicate through Pydantic models defined in `src/models.py`.
Configuration lives in `src/config.py` as Python dataclasses.

### Two Orchestration Modes

- **`exhaustive`** (default, `VerificationOrchestrator`): Route every snippet by type
- **`uncertainty`** (`UncertaintyOrchestrator`): Triage pass first, then verify only high-uncertainty snippets

### Key Design Decisions

1. **LLM abstraction** — All LLM calls go through `src/utils/llm.py:llm_call()`. Provider is set via `LLMConfig.provider` (mock, anthropic, openai, deepseek).
2. **Plugin architecture** — Verifiers extend `BaseVerifier` and register with `VerifierRegistry`. Adding a verifier = 1 new file + 1 registry line + 1 routing config line.
3. **Fuzzy location matching** — 25+ regex patterns in `location_parser.py` normalize error locations for alignment.
4. **Safe SymPy execution** — LLM-generated code runs in a subprocess sandbox with 10s timeout (`src/utils/sandbox.py`).
5. **Concurrent verification** — Snippets within a paper are verified in parallel across a thread pool (`num_workers`, default 8).
6. **Conservative math/statistical verdicts** — Only flag INVALID on provable contradictions (non-zero numeric residual, or numeric claim that fails recomputation).

## Configuration

Default config is at `src.config.default_config`. Override via:

```python
from src.config import PipelineConfig, LLMConfig

config = PipelineConfig(
    llm=LLMConfig(provider="anthropic", model="claude-opus-4-8"),
    orchestration_mode="uncertainty",
    uncertainty_threshold=0.30,
)
```

Environment variables: `PAPERENA_DATA_DIR`, `PAPERENA_OUTPUT_DIR`, `DEEPSEEK_API_KEY`, `ANTHROPIC_API_KEY`, `OPENAI_API_KEY`.

See `docs/CONFIGURATION.md` for full reference.

## Testing Notes

- **117 tests** across 9 test files, all pass with `provider="mock"` (offline).
- The mock LLM backend returns deterministic responses keyed on prompt/system-prompt keywords — see `src/utils/llm.py:_mock_llm_call()`.
- Verifier tests that hit a live provider need an API key. CI should use `--provider mock`.
- All tests are in `tests/` at the project root. The test config in `pyproject.toml` sets `pythonpath = ["."]`.

## Coding Conventions

- Python 3.11+ required.
- Use `from __future__ import annotations` for all modules.
- Type hints are used throughout — Pydantic models are the primary data interface.
- Verifiers must be **stateless** (reused across snippets), **error-resilient** (catch all exceptions in `verify()`), and return a result with `UNVERIFIABLE` status on failure.
- LLM prompts must include clear JSON output format instructions — the pipeline relies on `parse_json_response()`.
- New verifiers: extend `BaseVerifier`, set `name`, implement `verify()` and `can_verify()`.
- Formatting: not auto-enforced by a linter in this repo; match surrounding style (4-space indent, 100-char lines, snake_case).

## Further Documentation

- `docs/ARCHITECTURE.md` — Deep dive into design, data flow, and patterns
- `docs/API_REFERENCE.md` — Complete API reference for all modules
- `docs/CONFIGURATION.md` — Detailed configuration guide
- `docs/EXTENDING.md` — Step-by-step guide to adding verifiers, parsers, and metrics
- `docs/UNCERTAINTY_ORCHESTRATION.md` — Uncertainty mode, triage, statistical/citation verifiers, chunking
- `README.md` — Project overview with quick start, CLI commands, and dataset info
- `docs/math_verifier_v5_doc.md` — The definitive math verifier (`orchestrate-math-v5`): how it works, file map, how to run it, measured results. Earlier versions (v1–v4) are kept for comparison only.
