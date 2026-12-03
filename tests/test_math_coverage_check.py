"""Tests for scripts/math_coverage_check.py (extraction coverage, orchestrate-math-v4)."""

from __future__ import annotations

from scripts.math_coverage_check import check, find_blocks

PAPER = """# 1 Introduction

Theorem 1.1 implies that everything below is consistent with earlier work.

**Theorem 2.1.** Let $X$ be a compact metric space and let $f : X \\to X$ be a
continuous map with dense orbit. Then for every open set $U$ there is an $n$
such that $f^n(U)$ meets every other open set, and moreover the set of such $n$
is syndetic, has bounded gaps, and its complement has upper density zero in the
natural numbers whenever $X$ has no isolated points and $f$ is minimal as well.

*Proof.* Fix $U$. By Lemma 2.2 the orbit of any point of $U$ is dense, so the
first claim follows. For the second claim we argue by contradiction and use the
compactness of $X$ to extract a convergent subsequence of return times, whose
limit contradicts minimality. This completes the argument for the theorem. □

Lemma 2.2 (Density). Every orbit is dense.

Proof. Immediate from minimality. □

## 3 Applications

3.1. Corollary Under the hypotheses of Theorem 2.1 the system is mixing.

Claim 7: the bound is tight.
"""


def _snip(sid, typ, content):
    return {"snippet_id": sid, "snippet_type": typ, "content": content}


def _block_text(name_prefix):
    lines = PAPER.splitlines()
    for b in find_blocks(lines):
        if b["text"].lstrip("*# ").startswith(name_prefix):
            return b["text"]
    raise AssertionError(name_prefix)


def test_headers_found_and_prose_reference_rejected():
    report = check(PAPER, [])
    names = [r["name"] for r in report["results"]]
    assert names == ["Theorem 2.1", "Lemma 2.2", "Corollary 3.1", "Claim 7"]
    assert "Theorem 1.1" not in names          # "Theorem 1.1 implies ..." is prose
    assert report["summary"]["results_missing"] == 4
    assert report["summary"]["proofs_found"] == 2


def test_proofs_attach_to_their_result():
    report = check(PAPER, [])
    assert [p["proves"] for p in report["proofs"]] == ["Theorem 2.1", "Lemma 2.2"]
    assert set(report["results_without_proof_in_paper"]) == {"Corollary 3.1", "Claim 7"}


def test_full_snippets_are_covered():
    snippets = [
        _snip("p::THEOREM::0", "THEOREM", _block_text("Theorem 2.1")),
        _snip("p::PROOF::0", "PROOF", _block_text("Proof.* Fix")),
    ]
    report = check(PAPER, snippets)
    by_name = {r["name"]: r for r in report["results"]}
    assert by_name["Theorem 2.1"]["status"] == "covered"
    assert by_name["Lemma 2.2"]["status"] == "missing"
    assert report["proofs"][0]["status"] == "covered"
    assert report["proofs"][1]["status"] == "missing"


def test_truncated_statement_and_proof_are_flagged():
    snippets = [
        _snip("p::THEOREM::0", "THEOREM", "**Theorem 2.1.** Let $X$ be a compact metric space"),
        _snip("p::PROOF::0", "PROOF", _block_text("Proof.* Fix")[:150]),
    ]
    report = check(PAPER, snippets)
    by_name = {r["name"]: r for r in report["results"]}
    assert by_name["Theorem 2.1"]["status"] == "truncated_suspect"
    assert report["proofs"][0]["status"] == "partial"


def test_proof_split_across_steps_counts_as_covered():
    text = _block_text("Proof.* Fix")
    half = len(text) // 2
    snippets = [
        _snip("p::PROOF_STEP::0", "PROOF_STEP", text[: half + 30]),
        _snip("p::PROOF_STEP::1", "PROOF_STEP", text[half - 30 :]),
    ]
    assert check(PAPER, snippets)["proofs"][0]["status"] == "covered"


def test_name_match_does_not_confuse_2_1_with_2_10():
    snippets = [_snip("p::THEOREM::0", "THEOREM", "Theorem 2.10 states something else.")]
    by_name = {r["name"]: r for r in check(PAPER, snippets)["results"]}
    assert by_name["Theorem 2.1"]["status"] == "missing"


def test_ragged_snippet_reported():
    report = check(PAPER, [_snip("p::EQUATION::0", "EQUATION", "$$ a = b + ...")])
    assert report["ragged_snippets"][0]["snippet_id"] == "p::EQUATION::0"
