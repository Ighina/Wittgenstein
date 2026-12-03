import json, os
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
paper = open('../paper.md', encoding='utf-8').read()
Q85 = r"The first case occurs if and only if there is a class \( h \in H^{2}(X) \) whose restriction to a smooth fiber is non-trivial."
assert Q85 in paper
chk = ["checks/B11_linear_model.py"]
EV = "`checks/B11_linear_model.py`: `trials 156 failures 0`"


def nd(cid, conf, restate, attack, steps, ledger, cross, hint, note, alt=None, checks=None, evidence=""):
    return {"claim_id": cid, "outcome": "NO_DEFECT_FOUND", "error_detected": False, "confidence": conf,
            "severity": None, "category": None, "defect_location": None, "exact_quote": None,
            "evidence": evidence, "missing_hypothesis": None, "stated_elsewhere": None,
            "counterexample": None, "checks": checks or [],
            "passes": {"restate": restate, "attack": attack, "proof_steps": steps,
                       "hypothesis_ledger": ledger, "cross_statement": cross},
            "alternate_readings": alt or [], "prover_hint": hint, "prover_note": note,
            "new_claim_suggested": None}


R = []
R.append(nd("C81", 0.8,
    "For a Lagrangian fibration on an irreducible HK X (section set-up; lambda_xi and f_0 of 5.3.3 need 5.0.2) and phi in Sha, under H^2(R^1pi_*Q)=H^2(Gamma_Q) via f_0 and R^k pi^phi_*Q = R^k pi_*Q (5.0.1): d_2^phi(xi) = d_2(xi) + lambda_xi phibar for all xi in H^0(R^2 pi_*Q).",
    "phibar=0 gives d_2^phi=d_2 (consistent with 5.0.1). The sign +lambda phibar vs -lambda phibar is fixed by the gluing convention (x in X_i ~ phi_ij(x) in X_j) and Cech orientation; every later use (5.3.8-5.3.10) is insensitive to the sign.",
    "xi_j^phi - xi_i^phi = phi_ij^* xi_j - xi_i OK (gluing convention); homotopy formula OK (C82); 'gamma_ij of type (0,1)' GAP: if exp(v) is the flow of the real field v+vbar, gamma also has a (1,0) part iota_{vbar} xi_j, but only the (0,1) part enters the dbar-class (5.3.5 uses rho^{0,1}), harmless; [exp(tv)^* iota_v xi]=[iota_v xi] OK (Aut^0 acts trivially on R^1pi_*O, l.188); f_xi = lambda_xi f_0 OK by definition; rho^phi-cocycle = w_ijk + lambda_xi(v_ij+v_jk+v_ki) OK modulo transport of forms between charts of X^phi by translations (trivial on classes); class of the v-sum = phibar by 5.3.4 OK.",
    "Uses Lemma 5.3.1 (needs irreducible HK), 5.0.2, 2.2.5. Statement says only 'Lagrangian fibration' but the section set-up is HK: standing assumption, not an error.",
    "phibar is defined (l.33) in (Sha/Sha^0) tensor Q, so the formula lives in H^2(Gamma_Q); no torsion issue.",
    "prove", "Cech computation: rho^phi_ij = rho_ij + gamma_ij, apply f_0^{-1} and 5.3.4."))
R.append(nd("C82", 0.85,
    "For a vertical holomorphic field v and closed (1,1)-form xi_j: phi^* xi_j - xi_j = d int_0^1 exp(tv)^* iota_v xi_j dt, and the dbar-class of gamma is [iota_v xi_j] = f_xi(v) = lambda_xi f_0(v).",
    "Standard: d/dt phi_t^* xi = phi_t^* L_v xi, Cartan L_v = d iota_v + iota_v d, d xi = 0. v=0: both sides 0.",
    "Lines 1-4 OK. 'gamma of type (0,1)': convention GAP (a (1,0) piece iota_{vbar} xi_j with the real flow), irrelevant to the dbar-class. dbar-closedness: d gamma = phi^*xi - xi is (1,1), so (0,2) part vanishes, OK. Translation invariance of the class OK (l.188).",
    "Needs v vertical so exp(tv) preserves fibres and acts trivially on H^1(O_F).",
    "Consistent with 5.3.2 definition of f_xi.",
    "prove", "Cartan homotopy formula plus trivial Aut^0 action on R^1pi_*O."))
R.append(nd("C83", 0.92,
    "If phi in Sha' (phibar = 0 in (Sha/Sha^0) tensor Q, l.33) then d_2^phi = d_2.",
    "Linear model d_2^phi = d_2 + lambda phibar: phibar = 0 gives equality.",
    "Single step OK given C81.",
    "Sha' is defined at l.33 exactly by phibar = 0 (equivalently N phi in Sha^0, l.37/394).",
    "Consistent with C81.",
    "prove", "Substitute phibar = 0 into C81.", checks=chk))
R.append(nd("C84", 0.85,
    "For phibar != 0 (rationally): im r cap im r^phi = r(H^2(X)^0) = r^phi(H^2(X^phi)^0) in H^0(R^2 pi_*Q).",
    "Torsion worry (phibar nonzero integrally but zero rationally would break the first equality) is excluded: phibar is defined in (Sha/Sha^0) tensor Q (l.33). Random linear model of ker d_2 cap ker(d_2 + lambda phibar) = ker d_2 cap ker lambda for phibar != 0: 156 instances, 0 failures.",
    "im r = ker d_2: E_inf^{0,2} = ker d_2 cap ker d_3, d_3 lands in a quotient of H^3(B,Q)=0 [SY22] - d_3 not mentioned, trivially filled. ker d_2 cap ker d_2^phi iff lambda_xi phibar = 0 iff lambda_xi = 0 OK. lambda_xi = 0 iff xi|_F = 0 OK (5.0.2, f_0 iso). r(H^2(X)^0) = im r cap ker lambda, r^phi(H^2(X^phi)^0) = im r^phi cap ker lambda OK.",
    "Statement says only 'Lagrangian fibration'; HK used via 5.0.2/lambda - standing set-up.",
    "Consistent with C81, C83 and its use in C87.",
    "prove", "Linear algebra: ker d cap ker(d + lambda c) = ker d cap ker lambda for c != 0.",
    checks=chk, evidence=EV))
R.append({
    "claim_id": "C85", "outcome": "COUNTEREXAMPLE", "error_detected": True, "confidence": 0.82,
    "severity": "minor", "category": "Cross-statement inconsistency",
    "defect_location": "statement of Proposition 5.3.9 (l. 889), second sentence",
    "exact_quote": Q85,
    "evidence": ("As written the criterion refers to $H^2(X)$, the hyperkähler manifold itself. By Theorem 2.1.6 / 5.0.2 "
                 "a Kähler (ample) class on $X$ always restricts non-trivially to a smooth fiber, so the condition always holds "
                 "and the statement would give $b_2(X^\\varphi)=b_2(X)$ for every twist. This contradicts the second alternative "
                 "of the same proposition, Theorem C(2), and Remark 5.3.13 ($b_2(BG^n(S))=6=b_2(K^n(A))-1$ for a "
                 "Shafarevich–Tate twist of $K^n(A)$). The proof (l. 907–918) proves the criterion with $h\\in H^2(X^\\varphi)$ "
                 "('If there is a class in $H^2(X^\\varphi)$ restricting non-trivially…'), and Theorem C(1) and Prop. 5.3.10 "
                 "use $H^2(X^\\varphi)$. The same slip recurs in 5.3.12 ('Let $h \\in H^2(X,\\mathbb R)$ be the pullback of a "
                 "Kähler form on $Y$' with $f: X^\\varphi \\dashrightarrow Y$). Fix: replace $H^2(X)$ by $H^2(X^\\varphi)$; the "
                 "dichotomy $b_2(X^\\varphi)\\in\\{b_2(X),b_2(X)-1\\}$ itself is correct."),
    "missing_hypothesis": None,
    "stated_elsewhere": "Correct form in Theorem C (l.56-60), proof l.907, Prop 5.3.10 (l.920)",
    "counterexample": "Remark 5.3.13: X=K^n(A), X^phi=BG^n(S): H^2(X) has a Kähler class nontrivial on fibres, yet b_2(X^phi)=b_2(X)-1.",
    "checks": chk,
    "passes": {
        "restate": "Literal: X irreducible HK, phi in Sha: b_2(X^phi) in {b_2(X), b_2(X)-1}, and b_2(X^phi)=b_2(X) iff exists h in H^2(X) with h|_F != 0. Intended: h in H^2(X^phi).",
        "attack": "The criterion is always true on X (Kähler class), so the literal statement forces b_2(X^phi)=b_2(X) always; refuted by Remark 5.3.13. Linear model of the intended version: 0 failures.",
        "proof_steps": "(12) OK (C86); b_2 difference = rk r^phi - rk r OK; rk r = dim r(H^2(X)^0)+1 OK (ker r in H^2(X)^0); equality with r^phi(H^2(X^phi)^0) OK via 5.3.7/5.3.8; case split on H^2(X^phi) OK (C87). The proof proves the H^2(X^phi) version.",
        "hypothesis_ledger": "Irreducible HK used for 5.0.2, Prop 5.1.2 (H^0(R^1)=0), [SY22] H^3(B,Q)=0.",
        "cross_statement": "Statement contradicts its own proof, Theorem C and Remark 5.3.13."},
    "alternate_readings": ["Charitable: H^2(X) is a typo for H^2(X^phi); under that reading the proposition is correct and proved. Under the literal reading it is false."],
    "prover_hint": "refute",
    "prover_note": "Literal statement false (always-true criterion vs b_2 drop in Remark 5.3.13); the H^2(X^phi) version follows from C86/C87.",
    "new_claim_suggested": None})
R.append(nd("C86", 0.85,
    "b_2(X^phi) = b_2(B) + dim H^1(R^1 pi_*Q) + rk r^phi via Leray for Q_{X^phi}.",
    "E_2^{0,1} = H^0(R^1) = 0 (Prop 5.1.2; same sheaf for the twist by 5.0.1) so E_inf^{2,0} = H^2(B); d_2 out of E^{1,1} lands in H^3(B,Q)=0 [SY22]; nothing hits E^{1,1}; E_inf^{0,2} = im r^phi.",
    "h^2 = sum of E_inf OK; E_inf^{2,0} = E_2^{2,0} OK; E_inf^{1,1} = E_2^{1,1} OK; E_inf^{0,2} = ker d_2^phi cap ker d_3 = im r^phi (d_3 into a quotient of H^3(B)=0; unstated, trivially fine) OK.",
    "Leray SS exists for any continuous map, so non-Kählerness of X^phi is harmless; H^0(R^1)=0 transfers via 5.0.1.",
    "Consistent with 5.0.1 and Prop 5.1.2.",
    "prove", "Leray bookkeeping with E_2^{0,1}=0 and H^3(B,Q)=0."))
R.append(nd("C87", 0.88,
    "With (12) for X and X^phi: b_2(X^phi)-b_2(X) = rk r^phi - rk r; rk r = dim r(H^2(X)^0)+1 = dim r^phi(H^2(X^phi)^0)+1; rk r^phi equals that +1 if some class of X^phi is fibre-nontrivial, else +0; hence b_2(X^phi) = b_2(X) or b_2(X)-1.",
    "Random linear model (d_2, lambda with h_0 in ker d_2, lambda(h_0)=1, phibar): dim ker(d_2+lambda phibar) - dim ker d_2 in {0,-1}, equal to 0 iff some fibre-nontrivial element is in ker d_2^phi; 156 instances, 0 failures.",
    "Codim 1 => rk r = dim r(H^2(X)^0)+1: GAP as worded, filled because ker r is inside H^2(X)^0 (fibre restriction factors through r). 5.3.7/5.3.8 equality OK (if phibar=0, im r = im r^phi, intersect with ker lambda). Hyperplane via Prop 5.0.3 OK. 'Otherwise' case OK. Arithmetic OK.",
    "All hypotheses used.",
    "Consistent with C83, C84, C86; this is the proof of the H^2(X^phi) version of C85.",
    "prove", "Pure linear algebra once (12), C83 and C84 are granted.", checks=chk, evidence=EV))
R.append(nd("C88", 0.88,
    "Exists h in H^2(X^phi) with h|_F != 0 iff phibar in im d_2 (statement writes 'phi in H^2(Gamma_Q)' for phibar - notation slip).",
    "Linear model including the explicit xi' = (1+lambda_xi) h0bar - xi: lambda_{xi'} = 1 and d_2^phi xi' = 0 verified exactly whenever phibar in im d_2; equivalence verified, 0 failures.",
    "(=>) hbar in ker d_2^phi, lambda_h != 0, so phibar = -d_2(hbar)/lambda_h OK. (<=) h_0 with lambda=1 exists (rational fibre-nontrivial class rescaled) OK; d_2(h0bar)=0 since it lifts OK; lambda_{xi'} = 1 OK; d_2^phi(xi') = 0 OK; lift via ker d_2^phi = im r^phi (needs d_3=0, H^3(B,Q)=0) OK; lifted class has lambda=1 so fibre-nontrivial OK.",
    "HK used for h_0 and 5.0.2.",
    "Consistent with C81 and Theorem C.",
    "prove", "Linear algebra on d_2^phi = d_2 + lambda phibar with h_0 in ker d_2, lambda(h_0)=1.",
    checks=chk, alt=["'phi in H^2(Gamma_Q)' read as phibar - the only sensible reading."], evidence=EV))
json.dump({"reviews": R}, open('audit/adversary_B11.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print("ok", len(R))
