"""Offline tests: schema, ingestion, guards, propagation, exports and the mock end-to-end run."""
from __future__ import annotations

import base64
import copy
import json
from pathlib import Path

import pytest

from arggraph.diagnosis.propagate import propagate
from arggraph.evaluation.metrics import aggregate_run, calibration, score_paper
from arggraph.export.html import render_html
from arggraph.export.lean import export_candidates, export_skeleton
from arggraph.graph.build import assemble_graph, edges_to_schema
from arggraph.graph.validate import audit_graph, find_cycles
from arggraph.ingestion.ingest import ingest_paper, locate_quote
from arggraph.llm import MockBackend, call_agent, parse_json_response, render
from arggraph.pipeline import run_paper
from arggraph.routing.router import apply_routes
from arggraph.schema import (GRAPH_SCHEMA, normalise_spot_category, schema_errors)
from arggraph.verification.conditions import CONDITIONS, normalise_predictions
from arggraph.verification.evidence import evidence_bundle

PNG = base64.b64encode(b"\x89PNG\r\n\x1a\n" + b"0" * 32).decode()
PAPER_MD = f"""# A toy paper

## 1 Introduction

We assume the samples are independent. The estimator is unbiased under this assumption.

$$
E[\\hat\\theta] = \\theta \\tag{{1}}
$$

## 2 Results

Table 1 reports an accuracy of 78.2% on the benchmark, as shown in Figure 1.

![Figure 0](data:image/png;base64,{PNG})

Figure 1. Accuracy of the method on the benchmark across five seeds.

In Section 2 we later state that the accuracy is 72.4% for the same configuration.
We conclude that the method improves robustness in all domains.
"""


@pytest.fixture()
def paper(tmp_path: Path) -> dict:
    md = tmp_path / "paper.md"
    md.write_text(PAPER_MD, encoding="utf-8")
    return ingest_paper(md, tmp_path / "ingest", "spot_9999", {"title": "A toy paper"})


def _node(nid: str, quote: str, ptype: str, paper: dict) -> dict:
    start, end, match = locate_quote(paper["text"], quote)
    return {"node_id": nid, "paper_id": paper["paper_id"],
            "span": {"section": "S001", "section_title": "x", "start_char": start,
                     "end_char": end, "quote": quote, "match": match},
            "statement": quote, "proposition_type": ptype, "modality": "ASSERTED",
            "formalisation_status": "NOT_FORMALISED", "formalisation_candidate": None,
            "verification_route": "UNASSIGNED", "verification_plan": None, "dependencies": [],
            "linked_artifacts": [], "missing_context": None, "status": "UNVERIFIED",
            "verdict": None, "verification": None, "propagation": [], "candidate_error": False,
            "error_category": None, "confidence": 0.8, "rationale": "test"}


@pytest.fixture()
def graph(paper: dict) -> dict:
    nodes = [
        _node("N001", "We assume the samples are independent.", "ASSUMPTION", paper),
        _node("N002", "The estimator is unbiased under this assumption.", "THEORETICAL_CLAIM",
              paper),
        _node("N003", "Table 1 reports an accuracy of 78.2% on the benchmark",
              "EMPIRICAL_OBSERVATION", paper),
        _node("N004", "the accuracy is 72.4% for the same configuration",
              "EMPIRICAL_OBSERVATION", paper),
        _node("N005", "We conclude that the method improves robustness in all domains.",
              "CONCLUSION", paper),
    ]
    raw = [
        {"source": "N001", "target": "N002", "relation_type": "DEPENDS_ON",
         "logical_role": "PREMISE", "rationale": "assumption used"},
        {"source": "N003", "target": "N004", "relation_type": "CONTRADICTS",
         "logical_role": "REBUTTAL", "rationale": "values differ"},
        {"source": "N003", "target": "N005", "relation_type": "ENTAILS",
         "logical_role": "EVIDENCE", "rationale": "no derivation given"},
        {"source": "N002", "target": "N005", "relation_type": "SUPPORTS",
         "logical_role": "PREMISE", "rationale": "theory supports"},
        {"source": "N002", "target": "N404", "relation_type": "SUPPORTS",
         "logical_role": "PREMISE", "rationale": "dangling"},
    ]
    return assemble_graph(paper, nodes, edges_to_schema(raw), {"model": "test"})


def test_ingest_extracts_artifacts(paper: dict, tmp_path: Path) -> None:
    assert [f["figure_id"] for f in paper["figures"]] == ["F001"]
    assert (tmp_path / "ingest" / "figures" / "F001.png").exists()
    assert "[[FIGURE F001 | file: figures/F001.png]]" in paper["text"]
    assert "base64" not in paper["text"]
    assert paper["figures"][0]["label"] == "Figure 1"
    assert paper["equations"][0]["number"] == "1"
    assert len(paper["sections"]) >= 3
    assert any(x["kind"].startswith("Fig") and x["target"] == "F001"
               for x in paper["cross_references"])
    span = paper["raw_text_spans"][0]
    assert paper["text"][span["start_char"]:span["end_char"]].startswith("# A toy paper")


def test_locate_quote_exact_normalised_and_unresolved(paper: dict) -> None:
    text = paper["text"]
    s, e, m = locate_quote(text, "The estimator is unbiased")
    assert m == "exact" and text[s:e] == "The estimator is unbiased"
    s, e, m = locate_quote(text, "the  estimator is\nUNBIASED under this assumption")
    assert m == "normalised" and "unbiased" in text[s:e]
    assert locate_quote(text, "this sentence is nowhere in the manuscript at all")[2] == "unresolved"


def test_audit_enforces_quality_guards(graph: dict) -> None:
    audit = audit_graph(graph)
    guards = {v["guard"] for v in audit["guard_violations"]}
    assert {"edge_endpoints", "entails_justification", "contradiction_spans",
            "node_route"} <= guards
    assert all(e["target"] != "N404" for e in graph["edges"])          # dangling edge dropped
    assert not any(e["relation_type"] == "ENTAILS" for e in graph["edges"])   # downgraded
    contradiction = next(e for e in graph["edges"] if e["relation_type"] == "CONTRADICTS")
    assert len(contradiction["conflicting_spans"]) == 2
    assert audit["provenance_coverage"] == 1.0
    assert not audit["referential_integrity"]
    assert graph["nodes"][4]["dependencies"] == ["N003", "N002"]


def test_routing_makes_graph_schema_valid(graph: dict) -> None:
    audit_graph(graph)
    defaulted = apply_routes(graph, [
        {"id": "N003", "verification_route": "HUMAN_REVIEW_REQUIRED",
         "verifiability": "NOT_MACHINE_VERIFIABLE", "missing_context": "raw data"}])
    assert "N001" in defaulted and "N003" not in defaulted
    assert graph["nodes"][2]["status"] == "HUMAN_REVIEW_REQUIRED"
    assert graph["nodes"][1]["verification_route"] == "MATHEMATICAL_DEDUCTION"
    audit = audit_graph(graph)
    assert audit["schema_valid"], audit["schema_errors"]
    assert schema_errors(graph, GRAPH_SCHEMA) == []
    assert not any(v["guard"] in ("node_route", "edge_route") for v in audit["guard_violations"])


def test_cycle_detection(graph: dict) -> None:
    audit_graph(graph)
    assert find_cycles(graph) == []
    graph["edges"].append(dict(graph["edges"][0], edge_id="E099", source="N005", target="N001",
                               relation_type="SUPPORTS"))
    assert find_cycles(graph)


def test_propagation_marks_dependents_and_contradictions(graph: dict) -> None:
    audit_graph(graph)
    apply_routes(graph, [])
    graph["nodes"][1].update(status="FAILED", verification={"error_likelihood": 0.9})
    for n in (graph["nodes"][0], graph["nodes"][4]):
        n["status"] = "VERIFIED"
    conflict = next(e for e in graph["edges"] if e["relation_type"] == "CONTRADICTS")
    conflict.update(status="CONTRADICTED", verification={"error_likelihood": 0.8})
    effects = propagate(graph)
    by_target = {(e["target"], e["effect"]) for e in effects}
    assert ("N005", "CONDITIONAL_ON_FAILED_PREMISE") in by_target
    assert ("N003", "UNRESOLVED_CONTRADICTION") in by_target
    assert ("N004", "UNRESOLVED_CONTRADICTION") in by_target
    assert graph["nodes"][4]["status"] == "CONDITIONAL"
    assert graph["nodes"][1]["status"] == "FAILED"            # direct verdict untouched
    assert graph["nodes"][3]["status"] == "CONTRADICTED"


def test_predictions_guard_requires_graph_items(graph: dict) -> None:
    data = {"errors": [{"error_category": "Data Inconsistency (text-text)",
                        "location": "Section 2", "description": "78.2 vs 72.4",
                        "node_ids": ["N003", "N777"], "edge_ids": [], "confidence": 1.4}]}
    assert normalise_predictions(data, graph) == []
    err = data["errors"][0]
    assert err["error_category"] == "Data inconsistency" and err["node_ids"] == ["N003"]
    assert err["confidence"] == 1.0 and err["rank"] == 1
    no_item = {"errors": [{"error_category": "Equation / proof", "location": "Eq. 1",
                           "description": "x", "node_ids": [], "confidence": 0.5}]}
    assert normalise_predictions(copy.deepcopy(no_item), graph)       # rejected with a graph
    assert normalise_predictions(copy.deepcopy(no_item), None) == []  # fine for DIRECT


def test_evidence_bundle_links_figures(paper: dict, graph: dict, tmp_path: Path) -> None:
    audit_graph(graph)
    graph["nodes"][2]["linked_artifacts"] = ["Figure 1", "EQ001"]
    text, files = evidence_bundle(paper, graph, ["N003"], tmp_path / "ingest")
    assert "78.2%" in text and "source of N003" in text
    assert "figures/F001.png" in files and "F001 (Figure 1)" in text and "EQ001" in text


def test_exports(paper: dict, graph: dict, tmp_path: Path) -> None:
    audit_graph(graph)
    apply_routes(graph, [])
    graph["nodes"][1]["verification"] = {"lean_candidate": 'theorem t : "a\\b" = "a\\b" := rfl',
                                         "lean_skeleton_id": "L001"}
    graph["nodes"][0]["span"]["quote"] = 'has "quotes" and \\ backslash'
    lean = export_skeleton(graph, tmp_path / "graph.lean").read_text(encoding="utf-8")
    assert "def N001 : Proposition :=" in lean and '\\"quotes\\"' in lean
    assert "def relations : List Relation" in lean
    _, cands = export_candidates(graph, tmp_path / "formal_candidates.lean")
    assert cands[0]["item_id"] == "N002" and cands[0]["line_start"] <= cands[0]["line_end"]
    preds = {"errors": [{"rank": 1, "error_category": "Data inconsistency", "location": "S2",
                         "description": "</script><b>x</b>", "node_ids": ["N003"],
                         "edge_ids": [], "confidence": 0.7, "verification_route": None,
                         "evidence": None, "minimal_repair": None}]}
    html = render_html(graph, preds, paper, tmp_path / "graph.html").read_text(encoding="utf-8")
    assert "cytoscape" in html and "Export CSV" in html
    blob = html.split('id="data">', 1)[1].split("</script>", 1)[0]
    assert json.loads(blob)["errors"][0]["description"] == "</script><b>x</b>"


def test_scoring_and_calibration() -> None:
    gt = [{"gt_id": 1, "category": "Equation / proof"}, {"gt_id": 2, "category": "Figure duplication"}]
    preds = [{"error_category": "Equation / proof", "confidence": 0.9,
              "verification_route": "MATHEMATICAL_DEDUCTION"},
             {"error_category": "Data inconsistency", "confidence": 0.4,
              "verification_route": None}]
    pairs = [{"gt_id": 1, "pred_index": 0, "same_error": True, "location_match": True},
             {"gt_id": 2, "pred_index": 1, "same_error": False, "location_match": True}]
    s = score_paper(gt, preds, pairs)
    assert s["detected"] == [1] and s["localised"] == [1] and s["location_hit"] == [1, 2]
    agg = aggregate_run({"p": s})
    assert agg["recall"] == 0.5 and agg["precision"] == 0.5 and agg["category_accuracy"] == 1.0
    assert agg["paper_detection_rate"] == 1.0 and agg["route_accuracy_on_detected"] == 1.0
    assert agg["recall_by_category"]["Figure duplication"]["recall"] == 0.0
    assert calibration([(1.0, True), (0.0, False)])["brier"] == 0.0
    assert normalise_spot_category("Data Inconsistency (figure-text)") == "Data inconsistency"


def test_render_does_not_rescan_substituted_text() -> None:
    assert render("a {{x}} b", {"x": "\\frac{{y}}{2}"}) == "a \\frac{{y}}{2} b"
    with pytest.raises(KeyError):
        render("{{missing}}", {})
    assert parse_json_response('noise ```json\n{"a": 1}\n``` tail') == {"a": 1}


def test_call_agent_retries_with_validator_feedback(tmp_path: Path) -> None:
    seen = []

    def responder(_: dict) -> dict:
        seen.append(1)
        return {"pairs": [] if len(seen) > 1 else "bad"}

    backend = MockBackend(responders={"JUDGE": responder})
    res = call_agent(backend, "JUDGE", "judge",
                     {"ground_truth_listing": "g", "prediction_listing": "p"}, "m",
                     validator=lambda d: [] if isinstance(d["pairs"], list) else ["not a list"],
                     trace_dir=tmp_path)
    assert len(res.trace["attempts"]) == 2 and res.trace["attempts"][0]["problems"]
    assert json.loads((tmp_path / "judge.json").read_text(encoding="utf-8"))["ok"]


def test_mock_end_to_end(tmp_path: Path) -> None:
    md = tmp_path / "paper.md"
    md.write_text(PAPER_MD, encoding="utf-8")
    entry = {"paper_id": "spot_9999", "dirs": ["x"], "paper_md": md, "sha256": "0",
             "metadata": {"title": "A toy paper"}}
    status = run_paper(MockBackend(), entry, "mock", "mock-model", 1, "exp", tmp_path / "out",
                       CONDITIONS)
    assert status == {c: "ok" for c in CONDITIONS}
    rdir = tmp_path / "out" / "exp" / "mock" / "run1" / "spot_9999"
    for name in ("graph.json", "graph.html", "graph.lean", "formal_candidates.lean",
                 "verification_report.json", "verification_report.md", "predictions.json"):
        assert (rdir / "GRAPH_PLUS_TYPE_ROUTING" / name).exists(), name
    graph = json.loads((rdir / "GRAPH_PLUS_TYPE_ROUTING" / "graph.json").read_text("utf-8"))
    assert schema_errors(graph, GRAPH_SCHEMA) == []
    assert all(n["status"] != "UNVERIFIED" for n in graph["nodes"])
    report = json.loads((rdir / "GRAPH_PLUS_TYPE_ROUTING" / "verification_report.json")
                        .read_text("utf-8"))
    assert report["evaluation_only"]["spot_ground_truth"] is None
    manifest = json.loads((rdir / "manifest.json").read_text("utf-8"))
    assert "proposition_extraction" in manifest["prompt_sha256"]
    assert "graph_built.json" in manifest["artifact_sha256"]
    assert run_paper(MockBackend(), entry, "mock", "mock-model", 1, "exp", tmp_path / "out",
                     CONDITIONS) == {c: "cached" for c in CONDITIONS}
