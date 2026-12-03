import json, os
AUD = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "audit")
CH = ["checks/C02_C26_pd_checks.py"]


def R(cid, conf, ev, passes, hint, note, checks=None, alt=None):
    return {"claim_id": cid, "outcome": "NO_DEFECT_FOUND", "error_detected": False, "confidence": conf,
            "severity": None, "category": None, "defect_location": None, "exact_quote": None,
            "evidence": ev, "missing_hypothesis": None, "stated_elsewhere": None, "counterexample": None,
            "checks": checks or [], "passes": passes, "alternate_readings": alt or [],
            "prover_hint": hint, "prover_note": note, "new_claim_suggested": None}


out = []
out.append(R("C01", 0.85,
 "(=>) If $f\\in\\mathcal G_G(\\Omega)$, $f(0)=1$ and continuity give an open $W\\ni0$ with $f>0$ on $W$, so $W\\subset\\operatorname{supp}f_+\\subset\\Omega$, i.e. $0\\in\\operatorname{int}\\Omega$. The paper's contrapositive phrasing ('if $0\\notin\\operatorname{int}\\Omega$ then $f(0)=0$') is correct for continuous PD $f$ with $\\operatorname{supp}f_+\\subset\\Omega$: $f(0)\\ge0$ by PD and $f(0)>0$ would put a neighbourhood of 0 in $\\Omega$. (<=) Choose $U$ open, symmetric, relatively compact with $U+U\\subset\\Omega$; $1_U\\in L^2$, so $1_U*1_U$ is continuous, PD (autocorrelation, as $U=-U$), real, vanishes off $U-U=U+U\\subset\\Omega$, equals $\\lambda(U)>0$ at 0 and has integral $\\lambda(U)^2<\\infty$. Dividing by $\\lambda(U)$ gives an element of $\\mathcal G_G(\\Omega)$.",
 {"restate": "For Omega subset of G, G_G(Omega) nonempty iff 0 in int Omega.",
  "attack": "Omega closed with 0 on its boundary; Omega = {0}; Omega a neighbourhood: all consistent.",
  "proof_steps": "=> via |f|<=f(0) and continuity OK; U+U in Omega exists by continuity of addition OK; 1_U*1_U continuous PD OK (U open, finite positive measure, chosen so); support in U+U OK; normalisation OK.",
  "hypothesis_ledger": "Finite measure of Omega not needed for the equivalence; U must be chosen measurable and relatively compact (always possible in an LCA group).",
  "cross_statement": "Consistent with its use in C15 and C35 (D_G(Omega)>0 follows from the normalised witness, integral lambda(U))."},
 "prove", "=> by continuity at 0; <= via 1_U*1_U/lambda(U), U open relatively compact symmetric with U+U in Omega.",
 alt=["'symmetric neighbourhood U' read as an arbitrary, possibly non-measurable neighbourhood would make 1_U*1_U ill-defined; charitable reading: U open and relatively compact. The claim survives."]))
out.append(R("C02", 0.95,
 "Standard. $n=1$ gives $f(0)\\ge0$. With $n=2$ and points $0,g$, nonnegativity of $\\sum c_i\\bar c_j f(g_i-g_j)$ for all complex $c$ forces $\\begin{pmatrix}f(0)&f(-g)\\\\f(g)&f(0)\\end{pmatrix}$ to be Hermitian PSD, so $f(-g)=\\overline{f(g)}$ and $|f(g)|^2\\le f(0)^2$. Script `checks/C02_C26_pd_checks.py`: over $10^4$ random PSD $2\\times2$ matrices with equal diagonal, `C02 max(|b|-a) over PSD samples: 0`.",
 {"restate": "f: G -> C positive definite implies |f(g)| <= f(0) for all g (f(0) real, >= 0).",
  "attack": "f = 0, constants, characters, autocorrelations: all satisfy it.",
  "proof_steps": "No proof in paper; the standard 2x2 Gram argument is OK.",
  "hypothesis_ledger": "Complex coefficients are needed for Hermitian symmetry; the paper's definition (l. 58-64) uses c_i in C.",
  "cross_statement": "Used in C01, C26, C35 consistently."},
 "prove", "Specialise PD to n=1 and to n=2 with points (0,g); Hermitian symmetry from complex c, then det >= 0.", checks=CH))
out.append(R("C03", 0.8,
 "True, though asserted without proof. $f_+\\le 1_\\Omega$ gives $\\int f_+\\le\\lambda(\\Omega)$. For $f_-$: for compact $F$ of positive measure, positive definiteness tested against $h=1_F$ (by approximation from $C_c$, or by the Riemann-sum definition) gives $\\int f(t)\\,w_F(t)\\,dt\\ge0$ with $w_F(t)=\\lambda(F\\cap(F+t))\\le\\lambda(F)$, hence $\\int f_-\\,w_F/\\lambda(F)\\le\\int f_+$. LCA groups are amenable, so along a Folner net $w_F/\\lambda(F)\\to1$ uniformly on compacts; thus $\\int_C f_-\\le\\int f_+$ for every compact $C$, and since $f_-$ is continuous and $\\ge0$, $\\int f_-=\\sup_C\\int_C f_-\\le\\lambda(\\Omega)<\\infty$. The paper never relies on C03: $L^1$ membership is part of the definition of $\\mathcal G_G(\\Omega)$ and is proved directly for the limit in Theorem 8, (5)-(6).",
 {"restate": "f in P_1(G) real, supp f_+ in Omega, lambda(Omega) < inf implies f in L^1(G).",
  "attack": "Looked for a PD f on R with f <= 0 off a compact set but a non-integrable negative tail; the Folner averaging inequality int f_- <= int f_+ rules it out.",
  "proof_steps": "No proof given: a GAP, fillable by the standard Fejer/Folner averaging.",
  "hypothesis_ledger": "Omega measurable (implicit; the abstract says measurable).",
  "cross_statement": "Consistent with (6) in Theorem 8, which proves the same bound for the limit through the f_n."},
 "prove", "Averaging: int f (1_F*1_{-F})/lambda(F) >= 0 for Folner F, then inner regularity gives int f_- <= int f_+ <= lambda(Omega)."))
out.append(R("C04", 0.9,
 "Standard: for $f\\in L^1\\cap P(G)$, $\\hat f\\ge0$ (Bochner plus inversion; e.g. Rudin, Fourier Analysis on Groups, 1.4.2), and $\\hat f$ at the trivial character (the identity $0$ of $\\widehat G$) equals $\\int_G f\\,d\\lambda_G$. Numeric sanity on $\\mathbb R$ with autocorrelations having negative lobes: `g1 ... int f= 1.1e-16` (exactly $(\\int g)^2=0$, the boundary case), `g2 ... int f= 0.49999`; never negative.",
 {"restate": "f in L^1(G), continuous and PD implies int_G f >= 0.",
  "attack": "Autocorrelations of mean-zero g give int f = 0 (boundary), never negative.",
  "proof_steps": "Bochner gives f^ >= 0 OK (cited); f^(0) = int f with 0 the trivial character OK.",
  "hypothesis_ledger": "Integrability is used to define f^.",
  "cross_statement": "Used in C26 and in the display after (6) consistently."},
 "prove", "Or directly: int int f(y-x) h(x) h(y) >= 0 with h = 1_F for Folner F, divided by lambda(F).", checks=CH,
 alt=["'f^(0)' read as evaluation at the identity of the dual group (trivial character): the only sensible reading."]))
out.append(R("C15", 0.85,
 "Since $H$ is open, $\\operatorname{int}_H\\Omega=\\operatorname{int}_G\\Omega$; C01 applied in $G$ and in the LCA group $H$ (open subgroups are LCA) shows both classes are empty iff $0\\notin\\operatorname{int}\\Omega$. Then $D_G(\\Omega)=D_H(\\Omega)$ whatever the convention for $\\sup\\emptyset$ (0 as the paper says, or $-\\infty$). The value 0 rests on an unstated convention, which does not affect equation (1).",
 {"restate": "0 not in int Omega implies G_G(Omega) = G_H(Omega) = empty, hence D_G(Omega) = D_H(Omega); 0 in int Omega implies both nonempty.",
  "attack": "Omega in H with 0 on its boundary; Omega not containing 0: both classes empty, equality holds.",
  "proof_steps": "Emptiness via C01 OK; int in H = int in G for open H OK; '= 0' depends on convention, equality unaffected.",
  "hypothesis_ledger": "H open is used for the interior equivalence.",
  "cross_statement": "Consistent with C01."},
 "prove", "Equality of two sups over empty sets; the only content is int_H Omega = int_G Omega for open H plus C01.",
 alt=["sup of the empty set = -inf: both sides -inf, equality still holds; sup of the empty set = 0: as written."]))
out.append(R("C35", 0.85,
 "$D_G(\\Omega)>0$: Theorem 8 assumes $\\Omega$ is a closed neighbourhood of 0, and the normalised witness $1_U*1_U/\\lambda(U)$ of l. 37 lies in $\\mathcal G_G(\\Omega)$ with integral $\\lambda(U)>0$. So $\\int f\\ge D_G(\\Omega)>0$, $f\\not\\equiv0$, and $|f|\\le f(0)$ (C02) gives $f(0)>0$. The case split 'If $0<f(0)<1$' silently needs $f(0)\\le1$; this holds because $|f|\\le1$ a.e. (l. 251), $f$ is continuous, and Haar measure is positive on open sets, so $|f|\\le1$ everywhere. Then $h=f/f(0)$ has the same positive set, is PD, continuous, integrable, $h(0)=1$ and $\\int h\\ge D/f(0)>D$ (using $D\\le\\lambda(\\Omega)<\\infty$), a contradiction. The typo $d\\lambda_G(\\Omega)$ for $d\\lambda_G(g)$ is notational only.",
 {"restate": "In the proof of Thm 8: D_G(Omega) > 0; int f >= D implies f(0) != 0; with 0 < f(0) <= 1 the normalisation argument forces f(0) = 1.",
  "attack": "Case f(0) > 1: excluded by |f| <= 1 a.e. plus continuity. Case D = inf: excluded by D <= lambda(Omega).",
  "proof_steps": "D > 0 GAP (asserted; fillable from l. 37); f != 0 implies f(0) != 0 OK via C02; f(0) <= 1 GAP (follows from l. 251 plus continuity); normalisation contradiction OK.",
  "hypothesis_ledger": "0 in int Omega is used for D > 0; lambda(Omega) < inf for D < inf.",
  "cross_statement": "Consistent with C01 and C02."},
 "prove", "D > 0 from the witness 1_U*1_U/lambda(U); f(0) in (0,1] from |f| <= f(0) and |f| <= 1; then the f/f(0) argument."))
out.append(R("C26", 0.88,
 "For $f\\in\\mathcal G_G(\\Omega)$: $|f|\\le f(0)=1$ (C02), so $\\|f\\|_2^2\\le\\int|f|=\\int f_++\\int f_-\\le2\\int f_+\\le2\\lambda(\\Omega)$, using $\\int f\\ge0$ (C04). So $\\mathcal G_G(\\Omega)$ lies in the closed ball of radius $\\sqrt{2\\lambda(\\Omega)}$ of the Hilbert space $L^2(G)$, which is weakly sequentially compact (reflexivity; for a sequence, restrict to its separable closed span). Script: `g1 ... ||f||2^2= 0.6667  2int f+= 1.3333 ok True`, `g2 ... ||f||2^2= 0.6626  2int f+= 1.7407 ok True`.",
 {"restate": "G_G(Omega) lies in a ball {||f||_2 <= R} of L^2(G); bounded sequences in L^2 have weakly convergent subsequences.",
  "attack": "Tested the L^2 bound on PD autocorrelations with negative lobes; it holds.",
  "proof_steps": "Boundedness asserted: a GAP, filled by |f| <= 1 and int f >= 0; weak sequential compactness of balls in Hilbert space OK.",
  "hypothesis_ledger": "lambda(Omega) < inf is used for the bound.",
  "cross_statement": "Uses C02 and C04 within their hypotheses (f in L^1 by membership in G_G(Omega))."},
 "prove", "||f||_2^2 <= int|f| <= 2 int f_+ <= 2 lambda(Omega); then weak sequential compactness of Hilbert-space balls.", checks=CH))
out.append(R("C27", 0.92,
 "For $f_k\\in\\mathcal G_G(\\Omega)$, $c_k\\ge0$, $\\sum c_k=1$ (finitely many nonzero): $\\sum c_kf_k$ is real, continuous, PD (a nonnegative combination of PD forms), integrable and equal to 1 at 0. If $\\sum c_kf_k(x)>0$ then some $f_k(x)>0$, so $\\operatorname{supp}(\\sum c_kf_k)_+\\subset\\bigcup_k\\operatorname{supp}(f_k)_+\\subset\\Omega$. Mazur's lemma (Lemma 7) produces finite convex combinations, so $h_n\\in\\mathcal G_G(\\Omega)$.",
 {"restate": "G_G(Omega) is convex (under finite convex combinations).",
  "attack": "Cancellation in a combination can only shrink the positive set; no failure.",
  "proof_steps": "Asserted; each defining property is preserved OK.",
  "hypothesis_ledger": "Nothing beyond the definition is needed.",
  "cross_statement": "Lemma 7 yields finite convex combinations, matching l. 245."},
 "prove", "Check that each defining property is preserved by finite convex combinations; the positive set lies in the union of the positive sets."))
json.dump({"reviews": out}, open(os.path.join(AUD, "adversary_A.json"), "w", encoding="utf8"), ensure_ascii=False, indent=1)
print("ok", len(out))
