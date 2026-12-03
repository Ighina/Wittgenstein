"""Builds audit/verdicts.json from the adversary reviews, statement audits and verified Lean statuses."""
import glob, json, pathlib, sys

AD = pathlib.Path(__file__).resolve().parent.parent
claims = json.loads((AD / "audit/claims.json").read_text(encoding="utf-8"))["claims"]
rev = {}
for f in sorted(glob.glob(str(AD / "audit/adversary_*.json"))):
    for r in json.loads(pathlib.Path(f).read_text(encoding="utf-8"))["reviews"]:
        rev[r["claim_id"]] = r
dev = {}
for f in sorted(glob.glob(str(AD / "audit/statement_audit_*.json"))):
    d = json.loads(pathlib.Path(f).read_text(encoding="utf-8"))
    for a in d.get("audits", d.get("verdicts", d.get("results", []))):
        dev[a["claim_id"]] = a.get("deviations", [])

# Lean statuses confirmed by `math_v5_audit.py verify` (orchestrator runs).
LEAN = json.loads((AD / "checks/lean_status.json").read_text(encoding="utf-8"))

# Orchestrator decisions for claims that are not plain "Lean verdict" or "adversary found nothing".
OVR = {
    "C02": dict(severity="minor", category="Counterexample", conf=0.95,
                note="Lean refutation (G = ⊤, H = ⊥ on Fin 2). Only G⊠H ⊆ G∨H holds; the paper itself uses the inclusion (App. C-B, l. 436), so this is most likely a typo, and no later result depends on the equality."),
    "C15": dict(severity="minor", category="Missing hypothesis", conf=0.9,
                missing="G has no isolated vertices (and at least one edge), so that the construction satisfies Assumption 1",
                note="Lean refutation (V = Fin 3, single edge {0,1}, m = 2). The construction of the proof of Theorem 2(a) violates Assumption 1 at isolated vertices; Theorem 2(a) itself survives with a repaired alphabet (C13)."),
    "C19": dict(severity="critical", category="Counterexample", conf=0.95,
                note="Lean refutation on the audited statement: G = ⊥ on Fin 2 has χ = 1 but ξ = 2 under Definition 4 (non-adjacent ⇒ orthogonal). The valid bound is ξ(G) ≤ χ(Ḡ). Prop. 8 is invoked in the odd case of equation (2) (C35) for the main result."),
    "C33": dict(severity="critical", category="Invalid inference", conf=0.96,
                note="Lean refutation: (0,0)–(2,2) is an edge of H_5^2(4) (2+2 ≥ 4) but not of C5∨C5. The paper has just shown the reverse inclusion (C32, Lean-proved) and concludes (6) with 'Thus'. (6) is the first step of the proof of Claim 3 (C36), on which R_quantum(g) rests."),
    "C34": dict(severity="critical", category="Counterexample", conf=0.95,
                note="Lean refutation at m = 2: every vertex of C5^{⊠2} has degree 8, of its complement 16, so complement(C5^{⊠2}) ≇ C5^{⊠2}. Self-complementarity of C5 does not pass to strong powers. The step transfers bounds between ∨ and ⊠ powers in the proof of R_quantum(g) = ½ log2 5 (eq. (2))."),
    "C53": dict(severity="minor", category="Algebraic manipulation", conf=0.9,
                note="Lean refutation (n = 2, d = 1, G = ⊤, c = 1, u0 = i, u1 = 1: LHS = −2, RHS = 0; this pair is optimal for ϑ(K2) = 1). The definition of a_ij lacks a complex conjugate on ⟨c,u_i⟩; with conj(⟨c,u_i⟩)⟨c,u_j⟩ the identity holds and Theorem 5 survives."),
    "C26": dict(status="REFUTED", basis="python", severity="minor", category="Cross-statement inconsistency", conf=0.8,
                note="Verified Python counterexample (checks/C26_lemma4_convention.py): with Definition 4 (non-adjacent ⇒ orthogonal), X = {0,1,2}, |Y| = 1, f = x gives G^{(1)} = K3, ξ(K3) = 1, formula rate 0, but three perfectly distinguishable states are needed (rate log2 3). The proof (l. 186) itself uses a representation of Ḡ^{(m)}, and the lemma's own clause 'where we recall Ḡ^{(m)} denotes the complement' indicates ξ(Ḡ^{(m)}) was intended; possibly an overline lost in transcription. Not formalisable (quantum protocols)."),
    "C28": dict(status="REFUTED", basis="python", severity="critical", category="Cross-statement inconsistency", conf=0.8,
                note="Inherits the C26 counterexample (K3: formula 0 vs true rate log2 3 for every m). Section VI then evaluates this literal formula (ξ(C5^{∨m}) for g), so the computed quantum rate is not the operational one defined in §II; for g the operational quantity is ξ of the complement of C5^{∨m} ≅ C5^{⊠m}, whose upper bound 5^{m/2} the paper does not establish (adversary A6 numerics found no representation of C5⊠C5 below dimension 8-9, inconclusive)."),
    "C36": dict(status="REFUTED", basis="python", severity="critical", category="Misapplied result", conf=0.88,
                note="In the paper's convention ξ(H_5^2(4)) ≤ χ(complement of H) = 3 while ξ(C5∨C5) ≥ α(C5∨C5) = 4 (mutually non-adjacent vertices need mutually orthogonal vectors), so the first inequality ξ(C5∨C5) ≤ ξ(H_5^2(4)) is false (checks/C30_37_cayley.py). It rests on (6) (C33, Lean-refuted). Claim 3 itself still holds by another route (C38)."),
    "C35": dict(status="REVIEWED_ERROR", severity="minor", category="Invalid inference", conf=0.85,
                note="Equation (2) uses the false identity C5^{∨m} = C5^{⊠m} (C34, Lean-refuted) and Prop. 8 (C19, Lean-refuted) in the odd case. The final bound 3·5^{(m−1)/2} for ξ(C5^{∨m}) is still true via ξ(G) ≤ χ(Ḡ) and Prop. 7, so the defect is in the derivation."),
    "C37": dict(status="REVIEWED_ERROR", severity="minor", category="Misapplied result", conf=0.8,
                note="The quoted theorem of [21], read with the paper's definitions, fails at ℓ = 5, n = 1, d = 4 (H = C5 gives ξ_sym = 1, but any orthogonal representation of C5 needs dimension ≥ 2): [21] uses the opposite orthogonality convention / a different graph, so the citation is applied in the wrong convention."),
    "C27": dict(status="REVIEWED_ERROR", severity="minor", category="Invalid inference", conf=0.8,
                note="Zero error forces ρ_x ⟂ ρ_x' only for (x,x') ∈ E(G^{(m)}), not for edges of the complement (witness: p(0,0)=p(1,1)=1/2, f = x, d = 1, ρ0 = ρ1 is zero-error). Fix: quantify over E(G^{(m)})."),
    "C47": dict(status="REVIEWED_ERROR", severity="minor", category="Algebraic manipulation", conf=0.65,
                note="As written A is not Hermitian (umbrella representation of C5 with random phases: ‖A − A^H‖ ≈ 2.76; checks/C47_conjugate.py). Same defect as C53, which carries the Lean-certified finding; confidence kept below the findings threshold to avoid a duplicate."),
    "C44": dict(status="UNSETTLED", conf=0.5,
                note="Not settled. The numeric inequality ½ log2 5 < log2(5/2) holds and R_classical(g) ≥ log2(5/2) is sound (C40, C43). But R_quantum(g) = ½ log2 5 is derived from Theorem 4's formula, which is refuted against the paper's own definitions (C28), through steps that Lean refutes (C33 equation (6), C34) or that use the refuted Prop. 8 (C19). With the operational rate, the needed upper bound ξ(complement of C5^{∨m}) ≲ 5^{m/2} is not established; numerical search (adversary A6) found no representation of C5⊠C5 in dimension ≤ 7, which is inconclusive. The main quantum-advantage result is therefore unproven in this paper, not shown false."),
    "C38": dict(note_extra="Statement true (ξ(C5∨C5) ≤ χ(C5⊠C5) = 5 via (i,j) ↦ i+2j), but the paper's proof goes through (6) (C33, Lean-refuted) and the misapplied chain C36; the defect is reported there."),
    "C42": dict(note_extra="Sandwich true by another route (Theorem 3 lower bound, Prop. 7 + Claim 3 upper bound); the paper's transfer via C5^{∨2} = C5^{⊠2} is refuted (C34)."),
    "C12": dict(note_extra="Adversary: the ⇐ proof (l. 404-424) argues the inclusion labelled the wrong way round (it says it suffices to show E(G^{(m)}) ⊆ E(G^{∨m}), which Prop. 5 already gives); correct once labels are swapped. Minor proof-presentation defect."),
    "C51": dict(status="NOT_FORMALIZABLE", note="Tables I–III are images in this copy; the adversary did not review them for this claim."),
}

out = []
for c in claims:
    cid = c["claim_id"]
    r = rev.get(cid) or (rev.get("C47") if cid == "C53" else None)
    o = OVR.get(cid, {})
    lean = LEAN.get(cid)
    v = dict(claim_id=cid, deviations=dev.get(cid, []), checks=(r or {}).get("checks", []) if r else [],
             informal_review=r, missing_hypothesis=o.get("missing"))
    if lean in ("PASSED", "REFUTED") and "status" not in o:
        proved = lean == "PASSED"
        v.update(audit_status="PROVED" if proved else "REFUTED", error_detected=not proved,
                 confidence=0.95 if proved else o.get("conf", 0.93),
                 severity=None if proved else o.get("severity", "minor"),
                 category=None if proved else o.get("category"),
                 exact_quote=None if proved else (r or {}).get("exact_quote") or c["key_quote"],
                 channels=["lean", "adversary"], refutation_basis=None if proved else "lean",
                 evidence=o.get("note") or ((r or {}).get("evidence") or ""),
                 reasoning=("Lean " + lean + " on a statement the independent auditor found faithful; " +
                            "adversary outcome " + str((r or {}).get("outcome")) + ". " + o.get("note_extra", "")).strip())
    elif o.get("status"):
        st = o["status"]
        err = st in ("REFUTED", "REVIEWED_ERROR")
        v.update(audit_status=st, error_detected=err, confidence=o.get("conf", 0.5),
                 severity=o.get("severity") if err else None, category=o.get("category") if err else None,
                 exact_quote=((r or {}).get("exact_quote") or c["key_quote"]) if err else None,
                 channels=["adversary", "python"] if o.get("basis") == "python" else ["adversary"],
                 refutation_basis=o.get("basis", "informal") if err else None,
                 evidence=o["note"], reasoning=o["note"] + (f" Lean: {lean}." if lean else ""))
    else:
        oc = (r or {}).get("outcome")
        if oc in ("NO_DEFECT_FOUND",) or (lean is None and oc in ("PROOF_DEFECT",) and cid in ("C38", "C42")):
            v.update(audit_status="REVIEWED_OK", error_detected=False,
                     confidence=min(0.85, (r or {}).get("confidence", 0.5)), severity=None, category=None,
                     exact_quote=None, channels=["adversary"], refutation_basis=None,
                     evidence=(r or {}).get("evidence", ""),
                     reasoning=("Adversarial review found no defect in the statement. " + o.get("note_extra", "")).strip()
                     + (f" Lean: {lean}." if lean else ""))
        else:
            v.update(audit_status="UNSETTLED", error_detected=False, confidence=0.5, severity=None,
                     category=None, exact_quote=None, channels=["adversary"] + (["lean"] if lean else []),
                     refutation_basis=None, evidence=(r or {}).get("evidence", ""),
                     reasoning=f"Lean status {lean}; adversary outcome {oc}.")
    out.append(v)

# dependency context
st = {v["claim_id"]: v["audit_status"] for v in out}
for v, c in zip(out, claims):
    bad = [d for d in c["depends_on"] if st.get(d) == "REFUTED"]
    if bad:
        v["reasoning"] += " Rests on " + ", ".join(bad) + " (refuted)."

summary = sys.argv[1] if len(sys.argv) > 1 else ""
doc = dict(verdicts=out, verdict="CRITICAL_ERRORS", verdict_confidence=0.85, summary=summary)
(AD / "audit/verdicts.json").write_text(json.dumps(doc, ensure_ascii=False, indent=1), encoding="utf-8")
from collections import Counter
print(Counter(v["audit_status"] for v in out))
