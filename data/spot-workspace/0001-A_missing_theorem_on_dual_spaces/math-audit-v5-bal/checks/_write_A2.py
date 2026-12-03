import json
import os

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = open(os.path.join(BASE, '..', 'paper.md'), encoding='utf-8').read()


def R(cid, outcome, err, conf, sev, cat, loc, quote, ev, checks, passes, hint, note,
      cex=None, alt=None, new=None, mh=None, se=None):
    if quote:
        assert quote in P, quote
    return dict(claim_id=cid, outcome=outcome, error_detected=err, confidence=conf, severity=sev,
                category=cat, defect_location=loc, exact_quote=quote, evidence=ev,
                missing_hypothesis=mh, stated_elsewhere=se, counterexample=cex, checks=checks,
                passes=passes, alternate_readings=alt or [], prover_hint=hint, prover_note=note,
                new_claim_suggested=new)


rv = []
rv.append(R(
    "C11", "NO_DEFECT_FOUND", False, 0.9, None, None, None, None,
    "Standard. If: define $(a+ib)x=ax+bJx$; $J$ real-linear and $J^2=-I$ give a complex vector "
    "space; for $\\lambda=re^{i\\theta}$, $\\|\\lambda x\\|=r\\|\\cos\\theta\\,x+\\sin\\theta\\,Jx\\|"
    "=|\\lambda|\\|x\\|$. Only if: trivial. Linearity of $J$ (error_potential) is harmless: in the "
    "isometric version $J$ (case $s=0,t=1$) is an isometry, bijective since $J^2=-I$, and "
    "$J(0)=a\\Rightarrow J(a)=0\\Rightarrow a=J(0)=-a$, so $J(0)=0$ and Mazur-Ulam makes $J$ "
    "real-linear.",
    [],
    {"restate": "J:X->X on real Banach X; complex Banach structure with ix=Jx (isometric) iff "
                "J^2=-I and sI+tJ isometric for s^2+t^2=1.",
     "attack": "X=R (no such J; consistent), X=R^2 rotation (works); nonlinear J excluded by "
               "Mazur-Ulam.",
     "proof_steps": "no proof ('well known'); both directions OK as above",
     "hypothesis_ledger": "'map' read as real-linear; even if not, linearity follows",
     "cross_statement": "consistent with isomorphic criterion l.35 and with its use at l.124, "
                        "which needs J^2=-I (not J^2=I as printed there; see C22)"},
    "prove", "Define scalar action (a+ib)x=ax+bJx; homogeneity from isometry of cos(th)I+sin(th)J.",
    alt=["J bounded real-linear (intended)", "J arbitrary map: still true via Mazur-Ulam"]))

rv.append(R(
    "C19", "NO_DEFECT_FOUND", False, 0.8, None, None, None, None,
    "Cited result of [7] (left multipliers of a dual operator space are weak* continuous), a known "
    "theorem in the complex case. The paper applies it (l.124) to the real dual operator space "
    "$Y=X^\\dagger$; the real version is covered only by the standing remark that real versions of "
    "the operator-space basics were checked in [33,34,35,9,4] (l.90, l.108). Citation gap, not a "
    "checkable defect.",
    [],
    {"restate": "Every left operator-space multiplier on a dual operator space (real or complex) "
                "is weak*-continuous.",
     "attack": "finite-dimensional case trivial; no known counterexample",
     "proof_steps": "cited, no proof",
     "hypothesis_ledger": "real case implicitly assumed",
     "cross_statement": "used in C21 for the real space X^dagger"},
    "unclear", "Not formalisable (operator spaces absent from Mathlib); accept as citation.",
    alt=["complex case only (as in [7])", "real and complex case (as used in Thm 3.3)"]))

rv.append(R(
    "C21", "NO_DEFECT_FOUND", False, 0.75, None, None, None, None,
    "The argument for Thm 3.3(1) is sound once the sign slip of C22 is repaired ($J^2=-I$, not $I$): "
    "$L_i$ is a complex, hence (by [4, Thm 4.5]) real, multiplier of $Y=X^\\dagger$, weak* "
    "continuous by Thm 3.1, so it has a predual $J$ with $J^\\dagger=L_i$; $(J^2)^\\dagger=L_i^2=-I$ "
    "and injectivity of $T\\mapsto T^\\dagger$ give $J^2=-I$. $(sI+tJ)^\\dagger=sI+tL_i$ is a "
    "surjective isometry, hence $sI+tJ$ is an isometry ($\\|Tx\\|=\\sup_{\\varphi\\in Ball}"
    "|T^\\dagger\\varphi(x)|$ and $T^\\dagger(Ball)=Ball$). Criterion C11 gives the complex "
    "structure $W$; [23, 1.1.6] gives $W^*\\cong Y$ real isometrically, and $J^\\dagger=L_i$ makes it "
    "complex linear. The printed 'J² = I' is reported on the step C22. Part (1) itself is not "
    "printed (only the preamble, l.122); restatement reconstructed from the proof.",
    [],
    {"restate": "X real op space, Y = X^dagger with complex op-space structure => X has isometric "
                "complex Banach structure W with W* = Y complex isometrically, weak* homeomorphically.",
     "attack": "Example 2 (X = real dual of C) consistent: Banach-level complex structure exists, "
               "completely isometric op-space level fails.",
     "proof_steps": "L_i multiplier OK; real=complex multipliers (cited) OK; weak* cont. (Thm 3.1) "
                    "OK; predual J OK; 'J^2 = I' WRONG (should be -I; C22); sI+tJ isometric OK; "
                    "inverse sI-tJ OK (needs J^2=-I); W*~Y complex isometric OK",
     "hypothesis_ledger": "all used; '(X*)_r' at l.124 means X^dagger",
     "cross_statement": "criterion C11 needs J^2=-I, contradicting printed J^2=I; correct value "
                        "follows from the stated (J^2)*=-I"},
    "prove", "Repair J^2=-I via injectivity of the adjoint; the rest is standard duality.",
    alt=["part (1) as reconstructed from the proof; printed theorem omits parts (1)-(3)"]))

rv.append(R(
    "C22", "PROOF_DEFECT", True, 0.9, "critical", "Sign/Arithmetic error",
    "proof of Theorem 3.3 (1), l.124",
    "It is easy to see by duality theory that J² = I (since (J²)* = -I).",
    "The step concludes $J^2=I$ from $(J^2)^*=-I$. Since $T\\mapsto T^\\dagger$ is linear and "
    "injective, $(J^2)^\\dagger=-I=(-I)^\\dagger$ forces $J^2=-I$, not $I$; on $X\\ne 0$ the printed "
    "conclusion is false whenever the premise holds. Instance: $X=\\mathbb R^2$, $J$ = rotation by "
    "$90^\\circ$, adjoint = transpose. Script output:\n```\nJ^2 = [[-1, 0], [0, -1]]\n"
    "(J^2)^dagger = (J^2)^T = [[-1, 0], [0, -1]]  equals -I: True\n"
    "J^2 == I ? False   J^2 == -I ? True\n```\nThe next sentence ('So X has (isometric) complex "
    "structure by the criterion') needs $J^2=-I$ (C11), and the remark that $sI-tJ$ inverts $sI+tJ$ "
    "(C23) also needs $J^2=-I$: with $J^2=I$ one gets $(sI+tJ)(sI-tJ)=(s^2-t^2)I$. The printed value "
    "contradicts the criterion invoked in the following line; the intended $-I$ follows from the "
    "stated premise, so Thm 3.3(1) survives with a local repair.",
    ["checks/C22_sign.py"],
    {"restate": "J bounded real-linear on real Banach X with (J^2)^dagger = -I  ==>  J^2 = I "
                "(as printed).",
     "attack": "X=R^2, J=rotation: premise holds, J^2=-I != I.",
     "proof_steps": "adjoint injective OK; conclusion J^2 = I WRONG (should be -I)",
     "hypothesis_ledger": "premise (J^2)^dagger = L_i^2 = -I is correct",
     "cross_statement": "contradicts C11 (J^2=-I) and C23 (inverse sI-tJ) in the same paragraph"},
    "refute", "Witness X=R^2, J=[[0,-1],[1,0]]: (J^2)^T=-I but J^2=-I != I; the corrected claim "
              "J^2=-I is provable by adjoint injectivity.",
    cex="X = R^2, J = [[0,-1],[1,0]]: (J^2)^dagger = -I, yet J^2 = -I != I",
    alt=["'(J²)*' read as the real adjoint (J²)†: same conclusion; under every reading J² = -I"]))

rv.append(R(
    "C23", "NO_DEFECT_FOUND", False, 0.95, None, None, None, None,
    "With $J^2=-I$ and $s^2+t^2=1$: $(sI+tJ)(sI-tJ)=s^2I-t^2J^2=(s^2+t^2)I=I$, and the factors "
    "commute. Script:\n```\nJ^2=-I: (sI+tJ)(sI-tJ) = [[1, 0], [0, 1]] True\n"
    "J^2=+I: (sI+tJ)(sI-tJ) = [[(s - t)*(s + t), 0], [0, (s - t)*(s + t)]]  -> s^2-t^2, not I unless t=0\n```\n"
    "Correct under the true value $J^2=-I$; inconsistent with the printed '$J^2=I$' of the "
    "preceding sentence (defect reported on C22).",
    ["checks/C23_inverse.py"],
    {"restate": "J^2=-I, s^2+t^2=1 => sI-tJ is a two-sided inverse of sI+tJ.",
     "attack": "t=0, s=+-1 trivial; symbolic expansion OK",
     "proof_steps": "expand: OK",
     "hypothesis_ledger": "needs J^2=-I (C22 repaired) and s^2+t^2=1",
     "cross_statement": "fails under the printed J^2=I"},
    "prove", "Expand (sI+tJ)(sI-tJ)=s^2 I - t^2 J^2, use J^2=-I and s^2+t^2=1 (noncomm_ring)."))

rv.append(R(
    "C24", "NO_DEFECT_FOUND", False, 0.8, None, None, None, None,
    "Second criterion of [6, 1.6.4]: an operator space $Y$ that is the Banach dual of $W$ is "
    "completely isometrically $W^*$ iff each $Ball(M_n(Y))$ is weak* closed. For a net in "
    "$Ball(M_n(Y))$ with $y^\\lambda_{ij}\\to y_{ij}$ in $\\sigma(Y,W)$, taking real parts (the "
    "$y$'s are real functionals) gives $y^\\lambda_{ij}(x)\\to y_{ij}(x)$, i.e. "
    "$\\sigma(X^\\dagger,X)$ convergence; the real criterion puts $[y_{ij}]$ in the ball; the "
    "complex criterion gives $W^*\\cong Y$ completely isometrically. Notational slip only: "
    "'$\\sigma(X^*,X)$' means $\\sigma(X^\\dagger,X)$. Relies on [6, 1.6.4] in the real case "
    "(standing assumption l.90/108).",
    [],
    {"restate": "With W carrying the op-space structure from i_W: W -> Y*, W* = Y completely "
                "isometrically as complex op spaces.",
     "attack": "sigma(Y,W) convergence <=> sigma(X^dagger,X) convergence (real part / x -> ix)",
     "proof_steps": "net set-up OK; real parts OK; real criterion OK; complex criterion OK",
     "hypothesis_ledger": "needs W* = Y as dual Banach spaces from (1): supplied by C21",
     "cross_statement": "consistent with C21; Corollary 3.4 uses the mirror argument"},
    "unclear", "Not formalisable in Mathlib (operator spaces); informally sound."))

rv.append(R(
    "C25", "NO_DEFECT_FOUND", False, 0.8, None, None, None, None,
    "First inequality is C26 with $\\alpha=[\\varphi_{ij}(x_{kl})]$, "
    "$\\beta=-[\\varphi_{ij}(\\iota x_{kl})]$ (real). Second: triangle inequality plus "
    "$\\|[\\varphi_{ij}(\\iota x_{kl})]\\|\\le\\|[\\varphi_{ij}]\\|\\,\\|[\\iota x_{kl}]\\|_{M_n(X)}"
    "=\\|[\\varphi_{ij}]\\|\\,\\|[x_{kl}]\\|_{M_n(X)}$, using $J$ completely isometric (justified by "
    "a pointer to the unprinted 'proof of (2)'; plausible since $J$ is the predual of the complete "
    "isometry $L_i$ on $Y$ and $X\\subset X^{\\dagger\\dagger}$ completely isometrically). Supremum "
    "over $Ball(M_m(Y))=Ball(M_m(X^\\dagger))$: left side gives $\\|x\\|_{M_n(X)}$, middle gives "
    "$\\|x\\|_{M_n(W)}$ ($W\\subset Y^*$). Hence $\\|x\\|_X\\le\\|x\\|_W\\le 2\\|x\\|_X$; the "
    "constant 2 is a valid (not necessarily sharp) bound; at $n=1$ the norms agree by [23, 1.1.6]. "
    "Only GAP: 'J completely isometric' refers to an unprinted part.",
    ["checks/C26_realpart_norm.py"],
    {"restate": "For all n, ||x||_{M_n(X)} <= ||x||_{M_n(W)} <= 2||x||_{M_n(X)}; Id:W->X real "
                "isometry, complete contraction, cb inverse.",
     "attack": "constant 2 is an upper bound; inequality directions match 'complete contraction "
               "W->X'",
     "proof_steps": "Re-part ineq OK (C26); triangle + J c.i. GAP (cites unprinted (2)); sup OK",
     "hypothesis_ledger": "J completely isometric on X: used, justified elsewhere",
     "cross_statement": "consistent with C24 and C26"},
    "unclear", "Operator-space statement; only the scalar-matrix ingredient C26 is formalisable."))

rv.append(R(
    "C26", "NO_DEFECT_FOUND", False, 0.95, None, None, None, None,
    "With $M=\\alpha+i\\beta$, the entrywise conjugate $\\bar M=\\alpha-i\\beta$ has "
    "$\\|\\bar M\\|=\\|M\\|$, so $\\|\\alpha\\|=\\|(M+\\bar M)/2\\|\\le\\|M\\|$. Random check:\n"
    "```\nmax ||a||/||a+ib|| over 20000 random real pairs: 0.9999999969302105\n```",
    ["checks/C26_realpart_norm.py"],
    {"restate": "alpha, beta real m x n; ||alpha||_op <= ||alpha + i beta||_op.",
     "attack": "beta=0 equality; 20000 random instances, ratio <= 1",
     "proof_steps": "no proof given; conjugation argument OK",
     "hypothesis_ledger": "norm = l2 operator norm (also true for any conjugation-invariant norm)",
     "cross_statement": "used correctly in C25"},
    "prove", "alpha = (M + conj M)/2 and ||conj M|| = ||M||; triangle inequality.",
    alt=["operator norm (intended)", "Frobenius norm: also true"]))

json.dump({"reviews": rv}, open(os.path.join(BASE, 'audit', 'adversary_A2.json'), 'w',
                                encoding='utf-8'), ensure_ascii=False, indent=1)
print("ok", len(rv))
