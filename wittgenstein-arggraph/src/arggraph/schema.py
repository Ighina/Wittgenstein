"""Controlled vocabularies and JSON Schemas for the typed argument graph.

Everything the agents emit is validated against the schemas in this module, so
the vocabularies here are the single source of truth for prompts, validators,
exporters and metrics.
"""
from __future__ import annotations

from typing import Any

import jsonschema

SCHEMA_VERSION = "0.1"

# --------------------------------------------------------------------------
# Vocabularies
# --------------------------------------------------------------------------

PROPOSITION_TYPES: dict[str, str] = {
    "DEFINITION": "Establishes a concept, notation, metric, or formal object",
    "ASSUMPTION": "A condition taken as given for an inference",
    "BACKGROUND_FACT": "External factual or literature-based premise",
    "METHODOLOGICAL_CLAIM": "Claim about an experimental design or procedure",
    "EMPIRICAL_OBSERVATION": "Direct reported measurement or result",
    "STATISTICAL_CLAIM": "Claim involving uncertainty, significance, or comparison",
    "THEORETICAL_CLAIM": "Mathematical or formal result",
    "CAUSAL_CLAIM": "Claim that an intervention produces an effect",
    "INTERPRETATION": "Author's explanation of a result",
    "SCOPE_CONDITION": "Limits validity of a claim",
    "CONCLUSION": "Main result or takeaway",
}

MODALITIES = ["ASSERTED", "ASSUMED", "DEFINED", "HYPOTHESISED", "CONDITIONAL", "CITED", "NEGATED"]

FORMALISATION_STATUSES = [
    "NOT_FORMALISED", "CANDIDATE", "ATTEMPTED", "FORMALISED", "FAILED", "NOT_APPLICABLE",
]

# Direction convention for EVERY relation: source -> target, where support
# flows from source to target (source is the premise / evidence / instance /
# cause / qualifier; target is what relies on it).
RELATION_TYPES: dict[str, str] = {
    "SUPPORTS": "Source provides direct evidence or justification for target",
    "ENTAILS": "Target follows deductively from source plus implicit/explicit context",
    "DEPENDS_ON": "Target cannot be assessed without source",
    "EVIDENCED_BY": "Source is the empirical result (table/figure/measurement) grounding target",
    "CONTRADICTS": "Source and target cannot both hold under the same interpretation",
    "UNDERCUTS": "Source challenges the inferential link into target, not the endpoint itself",
    "QUALIFIES": "Source restricts the scope or strength of target",
    "INSTANTIATES": "Source is a concrete instance of the general target",
    "GENERALISES": "Target extends source beyond its directly tested setting",
    "FORMALISES": "Source is a formal representation of target",
    "CAUSES": "Source is claimed to produce target",
}

LOGICAL_ROLES = [
    "PREMISE", "EVIDENCE", "WARRANT", "BACKING", "QUALIFIER", "REBUTTAL",
    "INSTANCE", "DEFINITION", "CONSEQUENCE",
]

# Relations along which a failure of the source weakens the target.
SUPPORT_FLOW_RELATIONS = {
    "SUPPORTS", "ENTAILS", "DEPENDS_ON", "EVIDENCED_BY", "INSTANTIATES", "GENERALISES",
    "FORMALISES", "CAUSES",
}

VERIFICATION_ROUTES: dict[str, str] = {
    "MATHEMATICAL_DEDUCTION": "Identify definitions, assumptions, derivation steps and attempted "
                              "proof; attempt formalisation or symbolic checking",
    "NUMERICAL_CONSISTENCY": "Re-extract numbers and check arithmetic, units, totals and "
                             "cross-references",
    "STATISTICAL_AUDIT": "Check reported statistics, confidence intervals, significance claims, "
                         "sample sizes and comparison logic",
    "FIGURE_TABLE_CONSISTENCY": "Compare figures, captions, tables and textual claims",
    "EXPERIMENTAL_PROTOCOL_AUDIT": "Check whether the stated procedure supports the claimed result",
    "LITERATURE_GROUNDED_CHECK": "Assess external support for a factual premise",
    "DEFENSIBLE_INFERENCE": "Assess whether the stated premises warrant the conclusion, including "
                            "exceptions and scope",
    "CAUSAL_INFERENCE_AUDIT": "Check confounding, intervention, counterfactual reasoning and "
                              "generalisation",
    "HUMAN_REVIEW_REQUIRED": "Flag claims that cannot be reliably assessed automatically",
}

# Route -> verifier prompt template (prompts/<name>.md).
ROUTE_PROMPTS: dict[str, str] = {
    "MATHEMATICAL_DEDUCTION": "mathematical_verification",
    "NUMERICAL_CONSISTENCY": "numerical_verification",
    "STATISTICAL_AUDIT": "statistical_verification",
    "FIGURE_TABLE_CONSISTENCY": "figure_table_verification",
    "EXPERIMENTAL_PROTOCOL_AUDIT": "protocol_verification",
    "LITERATURE_GROUNDED_CHECK": "literature_verification",
    "DEFENSIBLE_INFERENCE": "defeasible_verification",
    "CAUSAL_INFERENCE_AUDIT": "causal_verification",
}

VERIFIABILITY = [
    "VERIFIABLE_FROM_MANUSCRIPT",
    "VERIFIABLE_WITH_EXTERNAL_EVIDENCE",
    "VERIFIABLE_ONLY_WITH_CODE_OR_DATA",
    "NOT_MACHINE_VERIFIABLE",
]

# Typed statuses. "VERIFIED" is rendered as "supported" in the HTML view.
STATUSES = [
    "UNVERIFIED", "VERIFIED", "CONDITIONAL", "INCONSISTENT", "FAILED", "CONTRADICTED",
    "UNDETERMINED", "HUMAN_REVIEW_REQUIRED", "ASSUMED",
]
FAILING_STATUSES = {"INCONSISTENT", "FAILED", "CONTRADICTED"}

VERDICTS = [
    "VALID", "VALID_CONDITIONAL", "INVALID", "INCONSISTENT", "UNSUPPORTED", "CONTRADICTED",
    "UNDETERMINED",
]

SPOT_CATEGORIES = [
    "Equation / proof",
    "Figure duplication",
    "Data inconsistency",
    "Statistical reporting",
    "Reagent identity",
    "Experiment setup",
]


def normalise_spot_category(cat: str | None) -> str:
    """Collapse SPOT sub-categories ("Data Inconsistency (figure-text)") to the six classes."""
    c = (cat or "").strip().lower()
    if c.startswith("data inconsistency"):
        return "Data inconsistency"
    for known in SPOT_CATEGORIES:
        if c == known.lower():
            return known
    for known in SPOT_CATEGORIES:
        if known.lower().split(" ")[0] in c:
            return known
    return cat or "Unknown"


# Routes considered appropriate for each proposition type (route-accuracy metric
# and router guard). The first entry is the default.
ROUTES_BY_PROPOSITION_TYPE: dict[str, list[str]] = {
    "DEFINITION": ["MATHEMATICAL_DEDUCTION", "DEFENSIBLE_INFERENCE", "NUMERICAL_CONSISTENCY"],
    "ASSUMPTION": ["DEFENSIBLE_INFERENCE", "MATHEMATICAL_DEDUCTION",
                   "EXPERIMENTAL_PROTOCOL_AUDIT"],
    "BACKGROUND_FACT": ["LITERATURE_GROUNDED_CHECK", "HUMAN_REVIEW_REQUIRED"],
    "METHODOLOGICAL_CLAIM": ["EXPERIMENTAL_PROTOCOL_AUDIT", "HUMAN_REVIEW_REQUIRED",
                             "FIGURE_TABLE_CONSISTENCY", "NUMERICAL_CONSISTENCY"],
    "EMPIRICAL_OBSERVATION": ["FIGURE_TABLE_CONSISTENCY", "NUMERICAL_CONSISTENCY",
                              "STATISTICAL_AUDIT"],
    "STATISTICAL_CLAIM": ["STATISTICAL_AUDIT", "NUMERICAL_CONSISTENCY"],
    "THEORETICAL_CLAIM": ["MATHEMATICAL_DEDUCTION"],
    "CAUSAL_CLAIM": ["CAUSAL_INFERENCE_AUDIT", "DEFENSIBLE_INFERENCE"],
    "INTERPRETATION": ["DEFENSIBLE_INFERENCE", "CAUSAL_INFERENCE_AUDIT"],
    "SCOPE_CONDITION": ["DEFENSIBLE_INFERENCE", "MATHEMATICAL_DEDUCTION"],
    "CONCLUSION": ["DEFENSIBLE_INFERENCE", "CAUSAL_INFERENCE_AUDIT", "MATHEMATICAL_DEDUCTION"],
}

ROUTES_BY_RELATION_TYPE: dict[str, list[str]] = {
    "SUPPORTS": ["DEFENSIBLE_INFERENCE", "NUMERICAL_CONSISTENCY", "FIGURE_TABLE_CONSISTENCY",
                 "STATISTICAL_AUDIT", "MATHEMATICAL_DEDUCTION", "LITERATURE_GROUNDED_CHECK"],
    "ENTAILS": ["MATHEMATICAL_DEDUCTION"],
    "DEPENDS_ON": ["MATHEMATICAL_DEDUCTION", "DEFENSIBLE_INFERENCE",
                   "EXPERIMENTAL_PROTOCOL_AUDIT"],
    "EVIDENCED_BY": ["FIGURE_TABLE_CONSISTENCY", "NUMERICAL_CONSISTENCY", "STATISTICAL_AUDIT"],
    "CONTRADICTS": ["NUMERICAL_CONSISTENCY", "FIGURE_TABLE_CONSISTENCY", "DEFENSIBLE_INFERENCE",
                    "MATHEMATICAL_DEDUCTION"],
    "UNDERCUTS": ["EXPERIMENTAL_PROTOCOL_AUDIT", "DEFENSIBLE_INFERENCE",
                  "CAUSAL_INFERENCE_AUDIT"],
    "QUALIFIES": ["DEFENSIBLE_INFERENCE", "MATHEMATICAL_DEDUCTION"],
    "INSTANTIATES": ["FIGURE_TABLE_CONSISTENCY", "EXPERIMENTAL_PROTOCOL_AUDIT",
                     "DEFENSIBLE_INFERENCE", "MATHEMATICAL_DEDUCTION"],
    "GENERALISES": ["DEFENSIBLE_INFERENCE", "CAUSAL_INFERENCE_AUDIT"],
    "FORMALISES": ["MATHEMATICAL_DEDUCTION"],
    "CAUSES": ["CAUSAL_INFERENCE_AUDIT"],
}

# Routes that the plan's route table names as appropriate for each SPOT class.
ROUTES_BY_SPOT_CATEGORY: dict[str, list[str]] = {
    "Equation / proof": ["MATHEMATICAL_DEDUCTION"],
    "Figure duplication": ["FIGURE_TABLE_CONSISTENCY"],
    "Data inconsistency": ["NUMERICAL_CONSISTENCY", "FIGURE_TABLE_CONSISTENCY"],
    "Statistical reporting": ["STATISTICAL_AUDIT"],
    "Reagent identity": ["HUMAN_REVIEW_REQUIRED", "EXPERIMENTAL_PROTOCOL_AUDIT"],
    "Experiment setup": ["EXPERIMENTAL_PROTOCOL_AUDIT", "HUMAN_REVIEW_REQUIRED"],
}

# --------------------------------------------------------------------------
# JSON Schemas
# --------------------------------------------------------------------------

_CONF = {"type": "number", "minimum": 0, "maximum": 1}
_STR_LIST = {"type": "array", "items": {"type": "string"}}

PLAN_SCHEMA: dict[str, Any] = {
    "type": "object",
    "required": ["verification_route", "verifiability", "required_inputs", "expected_output",
                 "tool_candidates", "risk_notes"],
    "properties": {
        "verification_route": {"enum": list(VERIFICATION_ROUTES)},
        "verifiability": {"enum": VERIFIABILITY},
        "required_inputs": _STR_LIST,
        "expected_output": {"type": "string"},
        "tool_candidates": _STR_LIST,
        "risk_notes": _STR_LIST,
    },
}

VERIFICATION_SCHEMA: dict[str, Any] = {
    "type": "object",
    "required": ["status", "verdict", "error_likelihood", "rationale"],
    "properties": {
        "verification_route": {"enum": list(VERIFICATION_ROUTES)},
        "status": {"enum": STATUSES},
        "verdict": {"enum": VERDICTS + [None]},
        "conditions": _STR_LIST,
        "formalisation_attempted": {"type": "boolean"},
        "lean_skeleton_id": {"type": ["string", "null"]},
        "lean_candidate": {"type": ["string", "null"]},
        "error_likelihood": _CONF,
        "candidate_error": {"type": "boolean"},
        "error_category": {"enum": SPOT_CATEGORIES + [None]},
        "rationale": {"type": "string", "minLength": 1},
        "needed_information": {"type": ["string", "null"]},
    },
}

NODE_SCHEMA: dict[str, Any] = {
    "type": "object",
    "required": ["node_id", "paper_id", "span", "proposition_type", "modality",
                 "formalisation_status", "verification_route", "dependencies",
                 "candidate_error", "error_category", "confidence", "rationale"],
    "properties": {
        "node_id": {"type": "string", "pattern": "^N[0-9]{3,}$"},
        "paper_id": {"type": "string"},
        "span": {
            "type": "object",
            "required": ["section", "start_char", "end_char", "quote"],
            "properties": {
                "section": {"type": "string"},
                "section_title": {"type": ["string", "null"]},
                "start_char": {"type": ["integer", "null"]},
                "end_char": {"type": ["integer", "null"]},
                "quote": {"type": "string", "minLength": 1},
                "match": {"enum": ["exact", "normalised", "fuzzy", "unresolved"]},
            },
        },
        "statement": {"type": "string"},
        "proposition_type": {"enum": list(PROPOSITION_TYPES)},
        "modality": {"enum": MODALITIES},
        "formalisation_status": {"enum": FORMALISATION_STATUSES},
        "formalisation_candidate": {"type": ["string", "null"]},
        "verification_route": {"enum": list(VERIFICATION_ROUTES) + ["UNASSIGNED"]},
        "verification_plan": {"oneOf": [PLAN_SCHEMA, {"type": "null"}]},
        "dependencies": _STR_LIST,
        "linked_artifacts": _STR_LIST,
        "missing_context": {"type": ["string", "null"]},
        "status": {"enum": STATUSES},
        "verdict": {"enum": VERDICTS + [None]},
        "verification": {"oneOf": [VERIFICATION_SCHEMA, {"type": "null"}]},
        "propagation": {"type": "array"},
        "candidate_error": {"type": "boolean"},
        "error_category": {"enum": SPOT_CATEGORIES + [None]},
        "confidence": _CONF,
        "rationale": {"type": "string"},
    },
}

EDGE_SCHEMA: dict[str, Any] = {
    "type": "object",
    "required": ["edge_id", "source", "target", "relation_type", "logical_role",
                 "verification_route", "status", "verdict", "confidence", "rationale"],
    "properties": {
        "edge_id": {"type": "string", "pattern": "^E[0-9]{3,}$"},
        "source": {"type": "string"},
        "target": {"type": "string"},
        "relation_type": {"enum": list(RELATION_TYPES)},
        "logical_role": {"enum": LOGICAL_ROLES},
        "verification_route": {"enum": list(VERIFICATION_ROUTES) + ["UNASSIGNED"]},
        "verification_plan": {"oneOf": [PLAN_SCHEMA, {"type": "null"}]},
        "justification": {"type": ["string", "null"]},
        "conflicting_spans": _STR_LIST,
        "missing_context": {"type": ["string", "null"]},
        "status": {"enum": STATUSES},
        "verdict": {"enum": VERDICTS + [None]},
        "verification": {"oneOf": [VERIFICATION_SCHEMA, {"type": "null"}]},
        "confidence": _CONF,
        "rationale": {"type": "string"},
    },
}

GRAPH_SCHEMA: dict[str, Any] = {
    "type": "object",
    "required": ["schema_version", "paper_id", "nodes", "edges"],
    "properties": {
        "schema_version": {"type": "string"},
        "paper_id": {"type": "string"},
        "generator": {"type": "object"},
        "nodes": {"type": "array", "items": NODE_SCHEMA},
        "edges": {"type": "array", "items": EDGE_SCHEMA},
        "audit": {"type": "object"},
    },
}

ERROR_PREDICTION_SCHEMA: dict[str, Any] = {
    "type": "object",
    "required": ["error_category", "location", "description", "confidence"],
    "properties": {
        "rank": {"type": "integer"},
        "error_category": {"enum": SPOT_CATEGORIES},
        "location": {"type": "string", "minLength": 1},
        "quote": {"type": ["string", "null"]},
        "description": {"type": "string", "minLength": 1},
        "node_ids": _STR_LIST,
        "edge_ids": _STR_LIST,
        "verification_route": {"enum": list(VERIFICATION_ROUTES) + [None]},
        "evidence": {"type": ["string", "null"]},
        "confidence": _CONF,
        "minimal_repair": {"type": ["string", "null"]},
    },
}

PREDICTIONS_SCHEMA: dict[str, Any] = {
    "type": "object",
    "required": ["errors"],
    "properties": {
        "errors": {"type": "array", "items": ERROR_PREDICTION_SCHEMA},
        "paper_verdict": {"type": "string"},
        "summary": {"type": "string"},
    },
}


def schema_errors(instance: Any, schema: dict[str, Any], limit: int = 12) -> list[str]:
    """Return human-readable schema violations (empty list == valid)."""
    validator = jsonschema.Draft202012Validator(schema)
    out = []
    for err in sorted(validator.iter_errors(instance), key=lambda e: list(e.absolute_path)):
        path = "/".join(str(p) for p in err.absolute_path) or "<root>"
        out.append(f"{path}: {err.message[:240]}")
        if len(out) >= limit:
            break
    return out


def vocab_block() -> dict[str, str]:
    """Rendered vocabulary tables shared by the prompts."""
    def table(d: dict[str, str]) -> str:
        return "\n".join(f"- `{k}` — {v}" for k, v in d.items())
    return {
        "proposition_types": table(PROPOSITION_TYPES),
        "relation_types": table(RELATION_TYPES),
        "verification_routes": table(VERIFICATION_ROUTES),
        "modalities": ", ".join(f"`{m}`" for m in MODALITIES),
        "logical_roles": ", ".join(f"`{m}`" for m in LOGICAL_ROLES),
        "verifiability": ", ".join(f"`{m}`" for m in VERIFIABILITY),
        "statuses": ", ".join(f"`{m}`" for m in STATUSES),
        "verdicts": ", ".join(f"`{m}`" for m in VERDICTS),
        "spot_categories": ", ".join(f'"{m}"' for m in SPOT_CATEGORIES),
    }
