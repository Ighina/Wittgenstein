import json, os
base = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
paper = open(os.path.join(base, '..', 'paper.md'), encoding='utf8').read()
q11 = r"\phi_C([y^i f(x)]) = res \left( \left[ \frac{(-1)^i i! f(x) \Omega_x}{G(x)^{i+1}} \right] \right)"
assert q11 in paper


def nd(cid, conf, restate, attack, steps, ledger, cross, hint, note, alt=None):
    return {"claim_id": cid, "outcome": "NO_DEFECT_FOUND", "error_detected": False, "confidence": conf,
            "severity": None, "category": None, "defect_location": None, "exact_quote": None,
            "evidence": attack, "missing_hypothesis": None, "stated_elsewhere": None,
            "counterexample": None, "checks": [],
            "passes": {"restate": restate, "attack": attack, "proof_steps": steps,
                       "hypothesis_ledger": ledger, "cross_statement": cross},
            "alternate_readings": alt or [], "prover_hint": hint, "prover_note": note,
            "new_claim_suggested": None}


R = []
R.append(nd("C01", 0.92,
    "For real sigma, F_inf (complex conjugation on V_sigma) is antiholomorphic, so iota_sigma⊗1 (C-linear) maps H^{p,q} to H^{q,p}; 1⊗c (antilinear) is Hodge conjugation; the fixed points of 1⊗c are H_B(R), a pure R-HS of weight i.",
    "Checked against Example 1.1 (both maps swap). The C-linear vs antilinear distinction is consistent. No degenerate case fails.",
    "No proof, cited as 'well-known'. Standard: F_inf^* of a (p,q)-form is a (q,p)-form, and H^{q,p} = conj H^{p,q}. OK.",
    "sigma real is used to make F_inf an automorphism of V_sigma.",
    "Consistent with C02 and C03 (iota_sigma⊗c is the composite and preserves the Hodge filtration).",
    "prove", "Standard Hodge theory; informal only."))
R.append(nd("C02", 0.88,
    "E/Q real, H^1 spanned by dx, dy; iota(dx)=dx, iota(dy)=-dy; both iota⊗1 and 1⊗c send dx±i dy to dx∓i dy.",
    "Recomputed: (iota⊗1)(dx+i dy) = dx - i dy (C-linear); (1⊗c)(dx+i dy) = dx - i dy (antilinear, dx and dy real). The two maps differ on dy (iota⊗1 gives -dy, 1⊗c gives +dy), but both swap C dz and C dz̄, consistent with antilinearity. 'C/Z^2' presumes a rectangular lattice. For a rhombic real lattice Qdx+Qdy is not the rational structure, but iota still acts as dx->dx, dy->-dy on complex cohomology, so the swap claim survives.",
    "Direct computation: OK.",
    "sigma real is used for iota. The rectangular-lattice simplification is expository, not load-bearing.",
    "Consistent with C01.",
    "prove", "Two-line linear/antilinear computation on the basis dz, dz̄.",
    alt=["Lattice Z^2 taken literally (rectangular) vs any real lattice: the swap statement holds under both."]))
R.append(nd("C03", 0.9,
    "The algebraic de Rham comparison I_sigma matches F^k with ⊕_{p≥k}H^{p,q}; for real sigma, 1⊗c on H_dR⊗_sigma C corresponds to F_inf⊗c on H_B⊗C, so H_dR⊗_sigma R ≅ (H_B⊗C)^{iota⊗c}.",
    "Compared with Deligne's real-Frobenius compatibility (de Rham conjugation ↔ F_inf⊗c): matches. The paper correctly writes iota⊗c, not 1⊗c.",
    "Cited [2, Prop. 1.4]; the statement matches the standard result. OK.",
    "sigma real is used to define iota_sigma.",
    "c_dR (l. 49) is then defined to correspond to 1⊗c on the Betti side, which is distinct from the de Rham 1⊗c; consistent.",
    "prove", "Citation check only (Deligne / [2] Prop. 1.4)."))
R.append(nd("C04", 0.9,
    "For a smooth hypersurface X ⊂ P^n: n=2m+2 ⇒ H^{2m+1}_prim(X) = H^{2m+1}(X); n=2m+1 ⇒ H^{2m}_prim ≠ H^{2m}; the comparison restricts to primitive parts.",
    "Odd case: H^{2m+1}(P^n)=0, so the Lefschetz part vanishes. Even case: h^m ≠ 0 in H^{2m}(X) (deg X = e > 0), so prim is a proper subspace of codimension 1. Boundary n=1 (X is e points, H^0 has dim e, prim has dim e-1): still ≠. OK.",
    "No proof; standard Lefschetz argument. OK.",
    "Smoothness is used for Hodge theory; nothing missing.",
    "Consistent with the mu formula (for even n, mu = b_{n-1}).",
    "prove", "Lefschetz hyperplane theorem plus nonvanishing of h^m."))
R.append(nd("C05", 0.85,
    "X_G smooth (char 0) ⇒ G_0..G_n is a regular sequence in k[x_0..x_n].",
    "Char 0: Euler gives G=(1/e)Σx_iG_i, so smoothness ⇔ V(G_0..G_n)={0}. n+1 homogeneous elements generating an m-primary ideal in a Cohen–Macaulay ring of dim n+1 form a regular sequence. Boundary e=1: the G_i are constants and generate the unit ideal, which is not a regular sequence under the usual convention (M/(x)M≠0). Harmless, since e>1 is assumed at l.178 and e=1 is declared vacuous there.",
    "Unproved remark; the standard argument fills it. OK.",
    "Needs char 0 (number field: stated) and e≥2 (stated at l.178, after the claim).",
    "Consistent with its use in C06/C18 (Jacobian ring finite-dimensional, socle in degree (n+1)(e-2)).",
    "prove", "Euler + Nullstellensatz + graded CM ⇒ regular sequence; assume e≥2.",
    alt=["If e=1 is allowed at l.81 the claim fails by convention (unit ideal). The paper excludes e=1 at l.178."]))
R.append(nd("C09", 0.9,
    "For γ ∈ H_{n-1}(X) and ω ∈ H^n(P^n∖X): ∫_γ res ω = (1/2πi)∫_{T(γ)} ω.",
    "Sign/normalisation check against Leray: ∫_{τ(γ)}ω = 2πi∫_γ Res ω. Local model n=1: ω=dz/z, T(pt) is a circle, the integral is 2πi and res=1. Matches.",
    "Cited standard result. OK.",
    "None.",
    "Consistent with the 1/(2πi) factors used later.",
    "prove", "Leray residue formula; local check with dz/z."))
R.append(nd("C10", 0.88,
    "res: F^pH^n(P^n∖X) → F^{p-1}H^{n-1}(X).",
    "Shift check: Ω/G (pole order 1, in F^n) maps to a holomorphic (n-1)-form in F^{n-1}, which matches p-1. The residue is a morphism of MHS of type (-1,-1). OK.",
    "The local description ω = dg/g∧ω1+ω2 (g a local equation, written G) ↦ ω1|_X is standard. OK.",
    "None needed.",
    "Consistent with Theorem 2.1 placing pole order r+1 in F^{n-1-r}.",
    "prove", "Log-complex description; the residue has type (-1,-1)."))
R.append({
    "claim_id": "C11", "outcome": "PROOF_DEFECT", "error_detected": True, "confidence": 0.72,
    "severity": "minor", "category": "Cross-statement inconsistency",
    "defect_location": "Griffiths map formula, display after l. 141 (l. 144-148), against Theorem 2.1 (l. 89-95)",
    "exact_quote": q11,
    "evidence": ("Taken literally, the formula is not well defined on the quotient $A_{c_X}/(Jac(S)\\cap A_{c_X})$ of Theorem 2.1, and it does not land in $H_0^{n-1-i,i}$. "
        "Witness: Fermat cubic $G=x_0^3+x_1^3+x_2^3$, $n=2$, $e=3$, $c_X=0$. The element $yG$ has charge $0=c_X$ and lies in $Jac(S)$ because $G=\\partial S/\\partial y$. So $[yG]=0$. "
        "The formula gives $\\phi_C([yG])=-\\mathrm{res}[G\\Omega/G^2]=-\\mathrm{res}[\\Omega/G]=-\\phi_C([1])$, and that is the nonzero holomorphic differential $dx_1/(3x_2^2)$ in $H^{1,0}$, not $0$. "
        "More generally, Griffiths reduction $\\sum A_jG_j\\Omega/G^{k+1}\\equiv\\frac1k\\sum\\partial_jA_j\\,\\Omega/G^k$ shows that changing $f$ by $Jac(G)$ changes the residue by a class in $F^{n-i}$. "
        "The formula is therefore correct only modulo $F^{n-i}$, i.e. after projecting to $H_0^{n-1-i,i}\\cong F^{n-1-i}/F^{n-i}$, which is what Griffiths' theorem actually says. "
        "The same applies to the $k$-rational $\\phi$ (l. 155): a de Rham class given by a residue is not of pure type, so '$\\phi$ induces $\\phi_C$' needs the graded or projection reading. "
        "The paper relies on the pure-type reading downstream: the periods of $\\phi_C(U_k)$ in Definition 2.2, and the placement in $H_0^{i,n-1-i}$ in Theorem 2.3. "
        "Script output: `c_X = 0 ; charges of y*G monomials: {0}` / `y*G in Jac(S): True` / `f*Omega/G^2 - Omega/G simplifies to: 0` / "
        "`residue form = dx1 / 3*x2**2 (nonzero holomorphic 1-form)` / `1 in Jac(S): False`."),
    "missing_hypothesis": None, "stated_elsewhere": None,
    "counterexample": "n=2, e=3, G=x0^3+x1^3+x2^3: [yG]=0 in the quotient, but the formula gives -res(Omega/G) ≠ 0.",
    "checks": ["checks/C11_welldef.py"],
    "passes": {
        "restate": "phi_C([y^i f]) = res[(-1)^i i! fΩ/G^{i+1}] as an element of H_0, well defined on A_{c_X}/Jac(S) and sending wt i to H_0^{n-1-i,i} (Thm 2.1); phi over k induces phi_C.",
        "attack": "Elements of Jac(S) of the form y^i G h or y^i(ΣA_jG_j) are sent by the formula to classes of lower pole order, which are generally nonzero. Explicit witness on a plane cubic.",
        "proof_steps": "Cited [4], [5]. Formula as an equality in H_0: WRONG literally (ill-defined); OK modulo F^{n-i}, i.e. after projection to H^{n-1-i,i}.",
        "hypothesis_ledger": "No hypothesis rescues the literal formula. Well-definedness on the quotient needs the projection to the graded piece.",
        "cross_statement": "Conflicts with C06 (domain taken mod Jac(S), image in H_0^{n-1-r,r}). Downstream, Def. 2.2 and Thm 2.3 need phi_C(U_k) of pure type, so they must use the projected map; periods of the raw residue would not match."},
    "alternate_readings": [
        "Literal: phi_C equals the residue class. This is ill-defined, so the claim fails.",
        "Charitable (standard Griffiths): phi_C([y^i f]) is the H^{n-1-i,i} component of res(...), i.e. res mod F^{n-i}. This is correct and consistent with Thm 2.1. Under this reading only the exposition is defective, but the periods ∫_γ phi_C(U_k) in P_X are then periods of the projected class, not of an algebraic residue."],
    "prover_hint": "refute",
    "prover_note": "Literal formula: [yG]=0 but res(GΩ/G^2)=res(Ω/G)≠0 for a plane cubic. Under the projection reading, prove it from Griffiths reduction.",
    "new_claim_suggested": "Well-definedness: res((-1)^i i! fΩ/G^{i+1}) depends on [y^i f] mod Jac(S) only modulo F^{n-i}H^{n-1}(X)."})
json.dump({"reviews": R}, open(os.path.join(base, 'audit', 'adversary_adv1.json'), 'w', encoding='utf8'),
          ensure_ascii=False, indent=1)
print("ok", len(R))
