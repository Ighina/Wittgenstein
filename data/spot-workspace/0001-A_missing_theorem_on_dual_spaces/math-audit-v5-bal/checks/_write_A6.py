import json
def R(cid,conf,hint,note,restate,attack,steps,ledger,cross,evid,checks=(),alt=()):
    return dict(claim_id=cid,outcome="NO_DEFECT_FOUND",error_detected=False,confidence=conf,severity=None,category=None,
        defect_location=None,exact_quote=None,evidence=evid,missing_hypothesis=None,stated_elsewhere=None,counterexample=None,
        checks=list(checks),passes=dict(restate=restate,attack=attack,proof_steps=steps,hypothesis_ledger=ledger,cross_statement=cross),
        alternate_readings=list(alt),prover_hint=hint,prover_note=note,new_claim_suggested=None)
rv=[]
rv.append(R("C28",0.85,"prove","W = X with matrix norms from Y^dagger via the Re-pairing; criterion BLM 1.6.4 in both directions; norm comparison with constants 1 and 2.",
 "Y = X^* as complex operator spaces. W := X with the operator space structure induced by X -> Y^dagger, x |-> Re <.,x>. Claim: W^dagger = Y real completely isometrically and weak*-homeomorphically; ||x||_W = ||x||; ||[x]||_W <= ||[x]||_X <= 2||[x]||_W.",
 "n=1: ||x||_W = sup_{phi in Ball Y}|Re phi(x)| = ||x|| (rotate phi). Matrix inequalities checked numerically with no violation. The constant 2 is a valid upper bound (not sharp; observed ratio <= 1.68).",
 "Re-pairing gives a real isometric embedding: OK. sigma(Y,W) convergence => Re convergence => (x -> ix) full convergence: OK (Re y(ix) = -Im y(x)). Complex 1.6.4 => ball weak* closed; real 1.6.4 => W^dagger = Y c.i.: OK (Y is the real Banach dual of W by Re-duality). l.160 ||Re A|| <= ||A||: OK ((A + conj A)/2). l.165: OK, see C29 (needs i-invariance of Ball(M_m(Y)), implicit). sup over Ball(M_m(Y)) of ||[phi_ij(x_kl)]|| = ||[x]||_{M_n(X)} since X is in X^** c.i.: OK.",
 "Only hypothesis: X^* = Y completely isometrically (complex). Used in the sup step and in complex 1.6.4. Unstated but true: multiplication by i is a complete isometry of Y (Y is a complex operator space).",
 "Consistent with Lemma 1.3 (Re-duality) and the parallel argument at l.134-140; no conflict with Thm 3.3.",
 "No defect. `checks/C29_matrix_norms.py`: max(||ReA||-||A||) = 0 (never positive), identity residual 0, max(||A||-||ReA||-||Re iA||) = 0, max ratio ||A||/max(||ReA||,||Re iA||) = 1.67 <= 2.",
 ["checks/C29_matrix_norms.py"]))
rv.append(R("C29",0.9,"prove","phi(x) = Re phi(x) - i Re phi(ix) entrywise, triangle inequality, and [i phi_ij] in Ball(M_m(Y)) so ||[Re phi_ij(i x_kl)]|| <= ||[x]||_W.",
 "For [phi_ij] in Ball(M_m(Y)), [x_kl] in M_n(X): ||[phi_ij(x_kl)]|| <= ||[Re phi_ij(x_kl)]|| + ||[Re phi_ij(i x_kl)]|| <= 2||[x_kl]||_{M_n(W)}.",
 "Entrywise identity and triangle inequality verified on 20000 random complex matrices; no violation.",
 "Identity phi(x) = Re phi(x) - i Re phi(ix): OK (C-linearity). Triangle inequality, ||iB|| = ||B||: OK. First term <= ||[x]||_W by definition of W's matrix norms: OK. Second term = ||[Re (i phi_ij)(x_kl)]|| with [i phi_ij] in Ball(M_m(Y)) (i is a complete isometry on complex Y), hence <= ||[x]||_W: GAP (unstated, standard, fillable).",
 "Uses complex-linearity of phi_ij and that scalar multiplication by i preserves Ball(M_m(Y)); both hold for a complex operator space.",
 "The analogous step in Thm 3.3 (l.138) invokes 'Jx = iota x completely isometric'; here the needed fact is the dual one on Y, which is automatic.",
 "No defect. Script output: identity residual 0; max(||A|| - ||ReA|| - ||Re(iA)||) = 0 (never positive).",
 ["checks/C29_matrix_norms.py"]))
rv.append(R("C42",0.85,"prove","=>: Remark 2 after Lemma 1.3; <=: Theorem 4.1 gives a complex predual whose dual is A complex isometrically, then Sakai.",
 "A complex C*-algebra. A is a von Neumann (W*) algebra iff A_r has an isometric real Banach predual.",
 "Finite-dimensional and commutative cases consistent (M_n(C), l^inf). No instance found.",
 "=>: a vN algebra has a complex predual, Remark 2 (l.77): (X_r)^dagger = X^* = A: OK. <=: Thm 4.1 yields a complex structure on X with X^* = A complex isometrically: OK; Sakai (a C*-algebra that is a dual Banach space is W*): OK. Parenthetical 'or by Remark 2 above' (Godefroy, unique preduals) applies only under extra uniqueness hypotheses; not load-bearing since Thm 4.1 suffices.",
 "No hypotheses beyond A complex C*-algebra; Theorem 4.1's hypothesis (real dual of X has complex Banach structure) is satisfied by A.",
 "Theorem 4.1's last assertion gives a complex dual equal to A with its GIVEN complex structure, which is what Sakai needs. Consistent.",
 "No defect. The alternative route via Remark 2 after Thm 4.1 is not self-sufficient (needs uniqueness of the predual), but it is offered only parenthetically."))
rv.append(R("C43",0.6,"unclear","Cited from [4, Sec. 3]; the meaning of 'up to complete isometry' must be fixed before formalising.",
 "A real operator space X admits at most one complex operator space structure up to complete isometry ([4, Section 3]).",
 "Under the reading 'any two complex structures J, J' on X give complex-linearly completely isometric complex operator spaces' the statement fails (J vs -J gives X vs its conjugate, cf. l.17 on spaces not isometric to their conjugate). Under the reading 'given the complex scalar multiplication, the complex matrix norms are determined by the real ones' (M_n(E)_r = M_n(E_r), l.118) it is true.",
 "No proof in the paper (citation).",
 "Not used by any proof in this batch.",
 "The paper itself (l.17) knows Y and conj(Y) need not be complex isometric, so the strong reading is clearly not intended; no finding under the charitable reading.",
 "Citation; cannot be checked against [4]. Ambiguous phrase; the charitable reading is true.",
 (),["(a) uniqueness of the complex matrix norms given the complex vector-space structure: true",
     "(b) uniqueness up to real complete isometry: true (near-vacuous)",
     "(c) any two complex structures give complex-linearly completely isometric spaces: false (conjugate spaces), clearly not intended"]))
rv.append(R("C44",0.8,"prove","A real *-isomorphism of real C*-algebras is a real complete isometry ([9, Thm 2.6]); transport the complex structure of the vN algebra.",
 "A real C*-algebra; if A^dagger-dagger is real *-isomorphic to (the realification of) a complex von Neumann algebra M then A^dagger-dagger has complex operator space structure completely isometrically.",
 "No counterexample: transport of structure through a real complete isometry.",
 "Real *-isomorphism => real complete isometry: OK (cited). M_r carries a complex op-space structure: OK. Needs that the operator space bidual structure of A^dagger-dagger agrees with its real C*-algebra (W*) structure: standard, real case covered by [9,4]: GAP (standard).",
 "Hypothesis (iii) used directly.",
 "Consistent with the (i)=>(iii) argument at l.253.",
 "No defect."))
rv.append(R("C45",0.75,"prove","Theorem 1.2 transfers complex op-space structure from A^dagger-dagger to A; then [5, Thm 4.14] (a real C*-algebra with complex op-space structure is a complex C*-algebra).",
 "A real C*-algebra; if A^dagger-dagger has complex operator space structure completely isometrically then A is (real *-isomorphic to) a complex C*-algebra.",
 "Quaternions as test: H^dagger-dagger = H has only Banach complex structure, (ii) fails, (i) fails; consistent.",
 "Thm 1.2 applied to X = A: hypothesis is exactly (ii): OK. [5, Thm 4.14] applied: OK as cited (not checkable). Note: Lemma 3.5 (l.191) cites '[5, Corollary 4.14]' for an injective-envelope statement, while here '[5, Theorem 4.14]' is used for a C*-algebra statement; possibly one numbered result containing both, or a citation-label slip; not a mathematical defect.",
 "Only hypothesis (ii); used for Thm 1.2.",
 "Depends on Theorem 1.2 (C04), whose proof (l.240) is outside this batch; C45 inherits its validity.",
 "No defect found in the step itself; it relies on Theorem 1.2 and a citation."))
rv.append(R("C47",0.85,"prove","H: real C*-algebra, finite-dimensional so H^dagger-dagger = H; left multiplication by i gives an isometric complex Banach structure; H is noncommutative of real dim 4, hence not a complex C*-algebra (only C^2); so by (ii)=>(i) it has no complex op-space structure.",
 "There is a real C*-algebra A (the quaternions) such that A^dagger-dagger has isometric complex Banach structure but (i) fails; hence (ii) cannot be weakened to Banach complex structure.",
 "Checked numerically: J q = i q satisfies J^2 = -I and s + tJ is isometric for s^2 + t^2 = 1 (residual 9e-16); ij - ji != 0, so H is noncommutative, while the only 2-dim complex C*-algebra is C+C. Hence (i) fails and Banach-(ii) holds.",
 "Citation only; the argument is reconstructable as above and consistent with the corollary itself.",
 "None.",
 "Consistent with the intro remark l.33 and with Corollary 4.5 (ii)=>(i).",
 "`checks/C47_quaternions.py`: max isometry/J^2 residual 8.9e-16; ij - ji = [0,0,0,2].",
 ["checks/C47_quaternions.py"]))
json.dump({"reviews":rv},open("audit/adversary_A6.json","w",encoding="utf-8"),indent=1,ensure_ascii=False)
print("ok", len(rv))
