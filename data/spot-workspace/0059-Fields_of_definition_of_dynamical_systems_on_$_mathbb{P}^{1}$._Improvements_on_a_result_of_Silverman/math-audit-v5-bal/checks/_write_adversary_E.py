import json, pathlib
audit = pathlib.Path(__file__).resolve().parent.parent
paper = (audit.parent / 'paper.md').read_text(encoding='utf-8')
q37 = r"either \(\xi\) contains \(x^d\) (which is clearly defined over \(k_\xi\)) or \(\xi\) satisfies condition (4)."
assert q37 in paper


def rev(cid, **k):
    base = dict(claim_id=cid, outcome="NO_DEFECT_FOUND", error_detected=False, confidence=0.6,
                severity=None, category=None, defect_location=None, exact_quote=None, evidence="",
                missing_hypothesis=None, stated_elsewhere=None, counterexample=None, checks=[],
                passes={}, alternate_readings=[], prover_hint="unclear", prover_note="",
                new_claim_suggested=None)
    base.update(k)
    return base


R = []
R.append(rev(
    "C37", outcome="COUNTEREXAMPLE", error_detected=True, confidence=0.93, severity="minor",
    category="Counterexample",
    defect_location="proof of Theorem 12, condition (3) (l. 242); same assertion at l. 44 (C19)",
    exact_quote=q37,
    evidence=(
        "For $\\phi = x^d + c$ with $c \\neq 0$ (char $k \\nmid d$, e.g. char 0): $\\phi(x)-\\phi(0)=x^d$, so $0$ has "
        "ramification index $d$, and $\\infty$ has index $d$. $\\phi' = d x^{d-1}$ vanishes only at $0$, so every other "
        "point has index 1. Hence the number of points with index $e$ is 2 for $e=d$ and 0 for $2\\le e<d$: condition (4) "
        "fails. $\\phi$ is not conjugate to $x^d$: $x^d$ has a finite superattracting fixed point ($0$), while for $x^d+c$ "
        "the only finite critical point $0$ is not fixed ($\\phi(0)=c\\ne0$). For odd $d$ (e.g. $x^3+1$, the case not "
        "already covered by condition (2)) the step does not deliver condition (4).\n\n"
        "Script output (checks/C37_polynomial_ramification.py):\n```\n"
        "phi=x^3+1: ramification points {0: 3, 'oo': 3}; counts by e {3: 2}; odd count exists: False; finite superattracting fixed pts: 0\n"
        "phi=x^5+1: ramification points {0: 5, 'oo': 5}; counts by e {5: 2}; odd count exists: False; finite superattracting fixed pts: 0\n```\n"
        "Repair: for a polynomial not conjugate to $x^d$, $\\infty$ is the unique exceptional (totally invariant) point, "
        "$\\phi^{-1}(\\infty)=\\{\\infty\\}$; running the l. 240/254 argument with $S$ = image of the exceptional point "
        "(one geometric point; a superattracting fixed point, hence a simple root of the fixed-point equation and separable, "
        "so also fine in char 2) gives the conclusion. Theorem 12(3) survives; the stated reduction to (4) does not."),
    counterexample=("phi(x) = x^3 + 1 over Q: the points of ramification index 3 are 0 and infinity (count 2), no other "
                    "ramified points; not conjugate to x^3."),
    checks=["checks/C37_polynomial_ramification.py"],
    passes=dict(
        restate=("For every polynomial phi of degree d>=2: phi ~ x^d, or there is e>=2 with an odd number of geometric "
                 "points of ramification index e."),
        attack="x^d + c, c != 0: two totally ramified points (0, oo), no others; refutes for every d with char not dividing d.",
        proof_steps=("Implicit route (l. 44): 'unique K-point with ramification index d' WRONG -- a finite point of index d "
                     "exists whenever phi = a(x-b)^d + c."),
        hypothesis_ledger="No hypothesis excludes x^d + c.",
        cross_statement="Same false assertion at l. 44 (C19), used for Theorem 3; both repairable via the exceptional point."),
    prover_hint="refute",
    prover_note=("Witness x^3+1 (char 0): index-3 points {0, oo}, all other points unramified; not conjugate to x^3 "
                 "(0 is critical but not fixed)."),
))
R.append(rev(
    "C29", confidence=0.6,
    evidence=(
        "Statement list (1)-(4) is lost in extraction; reviewed against the reconstruction. Condition (2): the induced "
        "endomorphism of $P_\\xi$ has degree $d$ (checked, C35); an even-degree endomorphism of a Brauer-Severi curve forces "
        "a rational point (fixed-point scheme of degree $d+1$ odd); then Lemma 11 -- OK. Condition (1): asserted that the "
        "Theorem 2 proof transfers (C36) -- GAP, plausible. Condition (3): the proof reduces to (4) via C37, which is FALSE "
        "($x^3+1$); the statement survives by using the exceptional point instead (defect reported on C37, not duplicated "
        "here). Condition (4): the step at l. 254 only covers char $k\\neq2$; in char 2 the inseparable degree of a closed "
        "point of S can be even, so unless the lost statement of (4) carries 'char k != 2' the proof has a char-2 gap. The "
        "proof also does not say it may assume the étale part of $\\mathcal A_\\xi$ trivial (needed for |S(K̄)| = number of "
        "upstairs points); fillable, since otherwise (1) applies."),
    passes=dict(
        restate=("phi over the separable closure K, xi its class; if (1) A_xi has non-trivial étale quotient, (2) d even, "
                 "(3) xi contains a polynomial, or (4) some e>=2 has an odd number of index-e points, then xi descends to "
                 "P^1_{k_xi}."),
        attack="No counterexample to the statement found; x^d+c descends trivially.",
        proof_steps="(2) OK; (1) GAP; (3) WRONG step (C37) but repairable; (4) OK for char != 2, GAP in char 2.",
        hypothesis_ledger=("'xi contains a morphism over K' used for Prop 10 (algebraicity, k_xi). char != 2 used in (4) but "
                           "not visibly in the statement (list lost)."),
        cross_statement="Lemma 11 and Prop 10 consistent; calligraphic/roman P confusion at l. 228/234 is extraction."),
    alternate_readings=["If the lost condition (4) includes 'char k != 2', the char-2 gap disappears."],
    prover_hint="unclear",
    prover_note="Not formalisable (stacks); informally provable once C37 is repaired via the exceptional point.",
))
R.append(rev(
    "C30", confidence=0.75,
    evidence=(
        "deg S = sum over closed points of $[k(s):k_\\xi]_s[k(s):k_\\xi]_i$ and |S(K̄)| = sum of separable degrees; the "
        "inseparable degree is a power of $p$, odd when $p\\neq2$, so the parities agree. Correct with its explicit "
        "hypothesis char k != 2. 'The assumption is equivalent to |S(K̄)| odd' needs P^1_{K̄} -> P_{xi,K̄} bijective on "
        "points, i.e. trivial étale part of A_xi (otherwise condition (1) applies) -- fillable gap. Char 2 not covered: "
        "noted under C29."),
    passes=dict(
        restate="For reduced finite S over k_xi with char k != 2: |S(K̄)| odd iff deg S odd; then [Bre24, L27] gives a rational point.",
        attack="char 2 with S a purely inseparable quadratic point: parity differs -- excluded by the hypothesis.",
        proof_steps="parity equivalence OK; [Bre24, L27] application OK.",
        hypothesis_ledger="char != 2 used exactly here.",
        cross_statement="Theorem 12's (4) must carry char != 2 or the char-2 case is unproved."),
    prover_hint="prove", prover_note="Parity: degree = sum of sep_deg * p^m with p odd.",
))
R.append(rev(
    "C32", confidence=0.65,
    evidence=(
        "Over perfect k the connected component of a finite group scheme is infinitesimal, and fppf torsors/gerbes banded "
        "by infinitesimal groups over perfect fields are trivial/neutral (e.g. H^1(k, mu_p) = k*/k*^p = 0, "
        "H^1(k, alpha_p) = k/k^p = 0), so the bijection on isomorphism classes of rational points is plausible. Stated as "
        "'it can be proved', no proof given; no defect found."),
    passes=dict(
        restate="G_xi -> G^D_xi is a relative gerbe with connected inertia; for perfect k, bijection on iso classes of k-points.",
        attack="Checked mu_p, alpha_p bands over perfect fields: trivial cohomology.",
        proof_steps="Asserted.", hypothesis_ledger="Perfectness essential.",
        cross_statement="Consistent with §1 using the reduced stabiliser A_phi."),
    prover_hint="unclear", prover_note="Not formalisable; standard H^1 vanishing for infinitesimal groups over perfect fields.",
))
R.append(rev(
    "C33", confidence=0.6,
    evidence=(
        "Assertion that Theorem 12's proof only uses the K-model hypothesis for algebraicity and the definition of k_xi; "
        "the proof (l. 234-254) uses it nowhere else. Inherits Theorem 12's issues (C37, char 2). No independent defect."),
    passes=dict(restate="If G_xi is algebraic, Theorem 12 holds without a model over K.", attack="none concrete.",
                proof_steps="Asserted; consistent with where the hypothesis is used.", hypothesis_ledger="OK.",
                cross_statement="Depends on C29."),
    prover_hint="unclear", prover_note="Not formalisable.",
))
R.append(rev(
    "C35", confidence=0.8,
    evidence=(
        "Read 'P_ξ → P_ξ' (induced endomorphism of the compression) for the printed '\\mathcal{P}_\\xi \\to P_\\xi': the "
        "justification ('base change ... P^1/Aut -> P^1/Aut induced by phi') describes the endomorphism, and the same "
        "calligraphic/roman conflation appears at l. 228, so this is an extraction artefact; the literal coarse-moduli map "
        "has degree 1. Degree: $q\\circ\\phi = \\psi\\circ q$ with $\\deg q = |A|$ gives $\\deg\\psi = d$. Script "
        "(checks/C35_quotient_degree.py): x^3, n=2 -> psi=y^3, deg 3; x(x^2+1)/(x^2+4) -> deg 3; n=3 example of deg 7 -> "
        "deg 7. Even-degree endomorphism of a Brauer-Severi curve: the fixed-point scheme has degree d+1, odd, so a rational "
        "point exists (valid over any field). Then Lemma 11."),
    checks=["checks/C35_quotient_degree.py"],
    passes=dict(restate="psi: P_xi -> P_xi induced by phi has degree d; d even => P_xi(k_xi) nonempty => descent.",
                attack="degree check on quotient examples passes.",
                proof_steps="degree OK; Silverman Cor 2.2 OK; Lemma 11 OK.", hypothesis_ledger="d even used.",
                cross_statement="Uses P_xi as in Lemma 11."),
    alternate_readings=["Literal reading 'coarse map 𝒫_ξ → P_ξ has degree d' is false (degree 1) but is a font-loss "
                        "artefact; the claim survives under the intended reading."],
    prover_hint="prove", prover_note="deg psi * n = n * d from q∘phi = psi∘q.",
))
R.append(rev(
    "C36", confidence=0.55,
    evidence=(
        "Assertion that the Theorem 2 argument (Bre24 Prop 28 -> cyclic, normal form, n=2, even degree) transfers after "
        "rigidifying by the connected inertia. Plausible: the étale quotient is the reduced stabiliser and the even-degree "
        "conclusion uses the characteristic-free Brauer-Severi argument. Not checkable in detail (needs Bre24 Prop 28 in the "
        "non-perfect setting); GAP, no concrete defect."),
    passes=dict(restate="If A_xi has non-trivial étale quotient, xi descends to P^1_{k_xi}.", attack="none concrete.",
                proof_steps="Asserted transfer -- GAP.",
                hypothesis_ledger="condition (1) ensures the rigidified gerbe is non-trivial.",
                cross_statement="Consistent with Remark 13."),
    prover_hint="unclear", prover_note="Not formalisable.",
))
out = audit / 'audit' / 'adversary_E.json'
out.write_text(json.dumps({"reviews": R}, ensure_ascii=False, indent=1), encoding='utf-8')
print("wrote", out)
