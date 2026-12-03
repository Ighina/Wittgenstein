import json, os
AD=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
paper=open(json.load(open(os.path.join(AD,'audit','run.json'),encoding='utf-8'))['paper_path'],encoding='utf-8').read()
q33=r"\geq -\frac{C}{2} \int_0^r dt \int_{C^{\mathscr{S}}(t)} g_r(o,x) d\sigma_t(x)"
q37=r"By using the First Main Theorem (see page 65), we see that \(0 \leq \overline{\delta}_f(a) \leq 1\)."
for q in (q33,q37): assert q in paper, q
JENSEN=("Since $\\|\\mathscr S\\|_h^2=c|\\phi|^2/h$ with $\\log|\\phi|^2$ harmonic, $\\mathscr R=-dd^c\\log h=dd^c\\log\\|\\mathscr S\\|_h^2$ globally; "
        "by the same Dynkin/Jensen step used for (5) and the FMT, $T^{\\mathscr S}(r,\\mathscr R)=\\int_{C(r)}\\log\\|\\mathscr S\\|_h\\,d\\pi_o^r-\\int_{C(r_0)}\\log\\|\\mathscr S\\|_h\\,d\\pi_o^{r_0}\\ge\\log\\|\\mathscr S\\|_{r,\\inf}-O(1)$ "
        "with NO curvature hypothesis (consistent with the scaled-Poincare example, where $T=\\log\\frac{1-r^2}{1-r_0^2}$ = circle mean of $\\log\\|dz\\|_h$ minus its $r_0$ value). "
        "Since $\\log^+(1/x)\\le \\varepsilon/x+\\log(1/\\varepsilon)$, $T(r,\\mathscr R)\\ge -\\varepsilon C r^2\\|\\mathscr S\\|_{r,\\inf}^{-1}-O(1)$ when $C>0$ (and $T(r,\\mathscr R)\\equiv0$ when $C=0$, since then $K\\equiv0$).")
R=[]
R.append(dict(claim_id="C33",outcome="COUNTEREXAMPLE",error_detected=True,confidence=0.93,severity="critical",
 category="Counterexample",
 defect_location="proof of Theorem 3.7, lower bound of T(r,R): second line (co-area step) and final bound, ll. 566-575",
 exact_quote=q33,
 evidence=("**Defect.** The co-area formula for $|\\hat x|$ reads $\\int_{D(r)}F\\,dV=\\int_0^r dt\\int_{C(t)}F\\,\\frac{d\\sigma_t}{|\\nabla|L||}$, and Lemma 2.12's own computation gives $|\\nabla |L||=\\|\\mathscr S\\|_h$. The line "
  "$\\ge -\\frac C2\\int_0^r dt\\int_{C(t)} g_r\\,d\\sigma_t$ drops the factor $1/\\|\\mathscr S\\|_h$; carrying it through gives $T\\ge -\\frac{C r^2}{4\\|\\mathscr S\\|_{r,\\inf}^{2}}$ (exponent 2), not exponent 1. "
  "Scaling test: under $h\\to\\lambda h$, $K\\to K/\\lambda$ (so $C\\to C/\\lambda$), $g_r K\\,dV$ is invariant so $T(r,\\mathscr R)$ is invariant, while $\\|\\mathscr S\\|_h\\to\\lambda^{-1/2}\\|\\mathscr S\\|_h$; hence the claimed bound $-Cr^2/(4\\|\\mathscr S\\|_{r,\\inf})\\propto\\lambda^{-1/2}\\to0$ while the LHS is a fixed negative number.\n\n"
  "**Counterexample** (checks/C33_scaled_poincare.py): $S=\\mathbb D$, $\\mathscr S=dz$ (Example 2.10, $R=1$), $h=2\\lambda/(1-|z|^2)^2$ in the paper's conventions ($dV=\\sqrt{-1}h\\,dz\\wedge d\\bar z$, $K=-h^{-1}\\partial_z\\partial_{\\bar z}\\log h$); sympy gives $K\\equiv-1/\\lambda$, so $-C\\le K\\le0$ with $C=1/\\lambda$. "
  "Both (8) (numerical quadrature) and the definition give $T(r,\\mathscr R)=\\log\\frac{1-r^2}{1-r_0^2}$. With $r_0=0.1$, $r=0.5$:\n```\nlam=1e+00 T=-0.277632 paper -Cr^2/(4||S||_inf)=-1.667e-01 holds=False | -Cr^2/(4||S||_inf^2)=-0.4444 holds=True\nlam=1e+04 T=-0.277632 paper -Cr^2/(4||S||_inf)=-1.667e-03 holds=False | -Cr^2/(4||S||_inf^2)=-0.4444 holds=True\nlam=1e+08 T=-0.277632 paper -Cr^2/(4||S||_inf)=-1.667e-05 holds=False\n```\n"
  "It fails for every normalisation of $\\|\\mathscr S\\|_h$ tried ($|\\phi|/\\sqrt h$, $|\\phi|/\\sqrt{2h}$) and, by the scaling, for any fixed normalisation once $\\lambda$ is large. The exponent-2 bound holds.\n\n"
  "**Downstream:** Theorems 3.7, 4.2, III and Cor. 3.8 cite this bound. Their conclusions nevertheless survive by a different route: "+JENSEN),
 missing_hypothesis=None,stated_elsewhere=None,
 counterexample="S = unit disc, form dz, h = 2*lam/(1-|z|^2)^2 (K = -1/lam, C = 1/lam), r0=0.1, r=0.5: T(r,R) = log(0.75/0.99) = -0.2776 < -C r^2/(4||S||_{r,inf}) ~ -1.7e-3 at lam = 1e4 (any normalisation of ||S||).",
 checks=["checks/C33_scaled_poincare.py"],
 passes=dict(restate="If -C<=K<=0 (C>=0 constant) then for r0<r<R: T(r,R) >= -C r^2/(4 ||S||_{r,inf}), ||S||_{r,inf}=inf over D(r) of ||S_x||_h.",
  attack="Scaling h->lam h: LHS invariant, RHS ~ lam^{-1/2}. Explicit scaled Poincare metric on D refutes it numerically.",
  proof_steps="(8): OK; drop r0-term since K<=0, g>=0: OK; K>=-C: OK; co-area without 1/||S|| weight: WRONG; d sigma_t = 2 pi t/||S|| d pi (Lemma 2.12): OK; bound by ||S||_inf and int_0^r t log(r/t) dt = r^2/4: OK.",
  hypothesis_ledger="-C<=K<=0 used for the dropped r0 term (K<=0) and the bound (K>=-C). Missing: the co-area weight. The 'by uniformization theorem ... there exists a metric' sentence plays no role in the bound.",
  cross_statement="Lemma 3.6's proof (l. 490) makes the same omission (I8 in assumptions.md). Lemma 2.12's computation d|L|/dn = ||S|| is exactly the missing weight."),
 alternate_readings=["Any constant normalisation of ||S||_h (|phi|/sqrt h vs |phi|/sqrt(2h)) - fails under each, by scaling."],
 prover_hint="refute",prover_note="Witness: disc, h = 2 lam/(1-|z|^2)^2, T(r,R)=log((1-r^2)/(1-r0^2)) vs bound ~ -r^2/(c sqrt(lam)(1-r^2)); take lam large.",
 new_claim_suggested="Corrected step: T(r,R) >= -C r^2/(4 ||S||_{r,inf}^2) (co-area with weight 1/||S||), or unconditionally T(r,R) >= log||S||_{r,inf} - O(1) via Jensen applied to R = dd^c log||S||_h^2."))
R.append(dict(claim_id="C35",outcome="NO_DEFECT_FOUND",error_detected=False,confidence=0.62,severity=None,category=None,
 defect_location=None,exact_quote=None,
 evidence=("The statement survives, but its only given proof ('Combining this with Theorem 3.4') rests on C33, which is false (reported there). Repair: "+JENSEN+
  " Plugging this into Theorem 3.4 (whose proof, (12)+(13), even gives $\\overline N$) yields Theorem 3.7 with constants depending on $C,r_0$. "
  "The display (item 13) prints $N_f$ (counting multiplicity) and $\\sum_{i=1}^q$ with summand index $j$; since $N\\ge\\overline N$ this is the weaker, still true, form. Theorem 3.4 at l. 462 also prints $N$ while Theorem I prints $\\overline N$."),
 missing_hypothesis=None,stated_elsewhere=None,counterexample=None,checks=["checks/C33_scaled_poincare.py"],
 passes=dict(restate="Under Thm 3.4 hypotheses and -C<=K<=0: (q-2)T_f <= sum N_f(r,a_j) + O(log T_f + C r^2/||S||_{r,inf} + log||S||_{r,sup} + log gamma + delta log r) off E_delta.",
  attack="Scaling h->lam h does not refute (log||S||_sup term under O absorbs); C=0 gives K=0, T(r,R)=0 consistent. No counterexample: the Jensen bound proves it.",
  proof_steps="Thm 3.4: assumed; T(r,R) >= -Cr^2/(4||S||_inf): WRONG (C33) but replaceable by the Jensen bound: GAP fillable.",
  hypothesis_ledger="-C<=K<=0 used only via C33; on the Jensen route it is needed only to compare log(1/||S||_inf) with C r^2/||S||_inf (C>0) or to get T(r,R)=0 (C=0).",
  cross_statement="N vs Nbar discrepancy between Thm I/(12) (Nbar) and the Thm 3.4/3.7 displays (N): harmless here, matters for C36."),
 alternate_readings=["O(.) with constant allowed to depend on C, r0 (needed for the repair)."],
 prover_hint="unclear",prover_note="Not formalisable at this level; informally prove via T(r,R) >= log||S||_{r,inf} - O(1) (Jensen on R = dd^c log||S||^2) plus Thm 3.4.",
 new_claim_suggested=None))
R.append(dict(claim_id="C36",outcome="NO_DEFECT_FOUND",error_detected=False,confidence=0.6,severity=None,category=None,
 defect_location=None,exact_quote=None,
 evidence=("Derivation audited. (i) As printed, Theorem 3.7 has $N_f$ not $\\overline N_f$; from $(q-2)T\\le\\sum N+o(T)$ one cannot bound $\\overline\\delta$ (wrong direction, $\\overline N\\le N$). The $\\overline N$ form is what (12)+(13) actually prove and what Theorem I states, so the corollary follows from the proof, not from the printed statement. "
  "(ii) $T\\to\\infty$ is forced by the hypothesis under reading A7 ($\\gamma$ locally integrable, divergent at $R$): since $\\|\\mathscr S\\|_{r,\\sup}\\ge\\|\\mathscr S\\|_{r,\\inf}$, $Cr^2/x+\\log y\\ge 1+\\log(Cr^2)$ (C>0), or $\\log y\\ge\\log\\|\\mathscr S\\|_{r_0,\\sup}$ (C=0), so bounded (monotone) $T$ would force $\\gamma$ bounded near $R$, contradicting $\\int^R\\gamma=\\infty$. Hence $\\log T/T\\to0$, $\\delta\\log r/T\\le\\delta\\cdot O(1)$ ($T\\ge c\\log r$ when $R=\\infty$), and $\\overline\\delta\\ge0$. "
  "(iii) Mixed signs: the SMT error is a positive combination $a/4+(1+\\delta/2)b+c/2$ ($a=Cr^2/\\|\\mathscr S\\|_{\\inf}\\ge0$, $b=\\log\\gamma$, $c=\\log\\|\\mathscr S\\|_{\\sup}\\ge -O(1)$), which is $\\le(1+\\delta/2)(a+b+c)+O(1)$, so the hypothesis controls it. (iv) Exceptional set: the complement of $E_\\delta$ accumulates at $R$ because $\\int_{E}\\gamma<\\infty=\\int^R\\gamma$ (needs $\\gamma\\ge0$, I3); limsup over all $r$ dominates limsup off $E$ (C49 logic). "
  "Caveat (reading): if $\\gamma$ may diverge only at 0 (e.g. $\\gamma=1/r$ on $(0,1)$), $E_\\delta$ can contain a neighbourhood of $R$, and $f(z)=z$ on $\\mathbb D$ with the flat metric and $a_j=2,3,4$ gives $\\sum\\overline\\delta=3>2$ with the hypothesis satisfied; this is the uncharitable reading of 'integrable on $(0,R)$ with $\\int_0^R\\gamma=\\infty$' and is not reported."),
 missing_hypothesis=None,stated_elsewhere="A7/I3 (gamma >= 0, divergence at R) are needed; the literal text 'integrable on (0,R)' with int = infinity is self-contradictory.",counterexample=None,checks=["checks/C37_disc_identity.py"],
 passes=dict(restate="Under Thm 3.4 hyps, -C<=K<=0 and limsup_{r->R}(C r^2/||S||_{r,inf} + log(gamma ||S||_{r,sup}))/T_f = 0: sum_j delta_bar_f(a_j) <= 2.",
  attack="T bounded (hyperbolic case) excluded by the hypothesis under A7; gamma divergent only at 0 gives a counterexample (uncharitable reading).",
  proof_steps="Divide Thm 3.7 by T: GAP (needs Nbar version, T->infty, exceptional set accumulating at R), all fillable.",
  hypothesis_ledger="-C<=K<=0 enters via Thm 3.7; growth hypothesis kills all error terms; gamma>=0 and divergence at R implicit.",
  cross_statement="Theorem 3.7 display uses N, the defect uses Nbar (l. 150); C37's 0<=delta_bar needs T->infty, which this hypothesis supplies."),
 alternate_readings=["gamma locally integrable with divergence at R: claim holds.","gamma allowed to diverge only at 0: claim false (f(z)=z on D, three omitted values)."],
 prover_hint="prove",prover_note="Abstract as C49 with g=0: divide the SMT (Nbar form) by T and use limsup subadditivity along the non-exceptional filter.",
 new_claim_suggested=None))
R.append(dict(claim_id="C37",outcome="COUNTEREXAMPLE",error_detected=True,confidence=0.9,severity="minor",category="Counterexample",
 defect_location="Section 1, remark after (3), l. 154",exact_quote=q37,
 evidence=("$0\\le\\overline\\delta_f(a)$ needs $\\limsup\\overline N/T\\le1$, which the FMT gives only as $\\overline N\\le N\\le T+m(r_0,a)$, i.e. only if $T\\to\\infty$. In the hyperbolic case $T$ can stay bounded and '$T\\ge O(\\log r)$' is vacuous ($\\log r\\to0$ as $r\\to R=1$). "
  "Witness (checks/C37_disc_identity.py): $S=\\mathbb D$, $\\mathscr S=dz$ (Example 2.10, the setting of Corollary II), $f(z)=z$, $a=0$. $T_f(r)=\\tfrac12\\log\\frac{1+r^2}{1+r_0^2}$, $\\overline N_f(r,0)=\\log(r/r_0)$; FMT residual $5.6\\cdot10^{-17}$.\n```\nr0=0.5 r=0.999999 T=0.235001 Nbar=0.693146 ratio=2.9495\n  limsup Nbar/T = 2.9495  => simple defect delta_bar_f(0) = -1.9495  (< 0)\nr0=0.1: delta_bar_f(0) = -5.7406\n```\n"
  "The upper bound $\\overline\\delta\\le1$ is fine. Impact limited: the hypotheses of Theorem III / Cor 3.8 force $T\\to\\infty$ (see C36), so the main results do not depend on this remark."),
 missing_hypothesis="T_{f,omega}(r) -> infinity as r -> R (assumptions.md I6); not stated at l. 154.",stated_elsewhere=None,
 counterexample="S = unit disc, form dz, f(z) = z, a = 0, r0 = 1/2: delta_bar_f(0) = 1 - log 2/(0.5 log 1.6) = -1.95.",
 checks=["checks/C37_disc_identity.py"],
 passes=dict(restate="For every nonconstant f and every a: T_{f,omega}(r) >= O(log r) and 0 <= delta_bar_f(a) <= 1.",
  attack="Hyperbolic exhaustion (R<infty) with bounded T: f(z)=z on D.",proof_steps="delta_bar<=1: OK (Nbar>=0, T>0); delta_bar>=0 from FMT: WRONG without T->infty.",
  hypothesis_ledger="Only 'f nonconstant'; the needed T->infty is absent.",cross_statement="Corollary II / Example 2.10 put the disc squarely in scope."),
 alternate_readings=["If read only for R = infinity (parabolic), T >= c log r -> infinity and the claim holds; the paragraph is stated for general S."],
 prover_hint="refute",prover_note="Witness f(z)=z on the disc, a=0: closed forms give limsup Nbar/T = log(1/r0)/(0.5 log(2/(1+r0^2))) > 1.",
 new_claim_suggested=None))
R.append(dict(claim_id="C48",outcome="NO_DEFECT_FOUND",error_detected=False,confidence=0.55,severity=None,category=None,
 defect_location=None,exact_quote=None,
 evidence=("The displayed inequality of Theorem 4.2 is missing from the manuscript (l. 755 'Then for any delta > 0' is followed directly by 'holds for all'). Reading it as the analogue of Theorem 3.7: $(q-2+2g)T_{f,\\omega}\\le\\sum\\overline N_f(r,a_j)+O(\\log T+Cr^2\\|\\mathscr S\\|_{r,\\inf}^{-1}+\\log\\|\\mathscr S\\|_{r,\\sup}+\\log\\gamma+\\delta\\log r)$. "
  "Under that reading it follows from Theorem 4.1 plus a lower bound for $T(r,\\mathscr R)$; the paper's lower bound (C33) is false, but "+JENSEN+
  "\n\nNote for the orchestrator (dependency C43, proof of Theorem 4.1, ll. 712-722): the chain proves $\\int_{r_0}^r\\frac{dt}{t}\\int f^*(K'\\omega)\\ \\ge (2-2g)T+O(1)$, but this term enters (16)/(17) with a minus sign, so an UPPER bound is needed; and the step $\\int N K'\\omega\\ge\\int(T+O(1))K'\\omega$ uses $N\\le T+O(1)$ against a sign-changing $K'$. Both are repairable: $N(r,\\zeta)=T-m(r,\\zeta)+O(1)$ and $\\int_{\\mathscr R} m(r,\\zeta)|K'|\\omega(\\zeta)\\le\\sup|K'|\\int_{C(r)}\\int_{\\mathscr R}\\log u_\\zeta(f)\\,\\omega(\\zeta)\\,d\\pi=O(1)$, giving the equality $(2-2g)T+O(1)$ (given $\\int\\omega=1$, I4/I5)."),
 missing_hypothesis=None,stated_elsewhere=None,counterexample=None,checks=[],
 passes=dict(restate="(display missing) Under Thm 4.1 hyps and -C<=K<=0, the Thm 3.7 analogue with (q-2+2g)T_{f,omega} and Nbar.",
  attack="No counterexample under the natural reading.",
  proof_steps="'Similar to Theorem 3.7': relies on C33 (WRONG, repairable); Thm 4.1 proof has a direction GAP at (17) (C43), repairable.",
  hypothesis_ledger="-C<=K<=0 only through the T(r,R) bound.",cross_statement="Statement text incomplete; the O-term exponent of ||S||_inf inherits C33's error but the stated term still suffices via Jensen."),
 alternate_readings=["Display missing: any reading other than the Thm 3.7 analogue is unsupported by the text."],
 prover_hint="unclear",prover_note="Statement incomplete in the source; informally: Thm 4.1 + T(r,R) >= log||S||_{r,inf} - O(1).",
 new_claim_suggested="C43 step (ll. 712-722): the bound on int dt/t int f^*(K' omega) is proved in the direction opposite to the one used in (17); should be the equality (2-2g)T + O(1)."))
R.append(dict(claim_id="C49",outcome="NO_DEFECT_FOUND",error_detected=False,confidence=0.9,severity=None,category=None,
 defect_location=None,exact_quote=None,
 evidence=("The abstract lemma as restated is true provided the filter $F$ is non-trivial (NeBot), i.e. the complement of $E_\\delta$ accumulates at $R$ (listed in the claim's assumptions), and $T>0$ eventually. Proof: eventually along $F$, $q-2+2g\\le\\sum_j \\overline N_j/T+\\varepsilon$; take $\\limsup_F$: $q-2+2g\\le\\limsup_F\\sum_j\\le\\sum_j\\limsup_F\\le\\sum_j\\limsup_G$ (boundedness of $\\overline N_j/T$ gives the boundedness side conditions; $F\\le G$ with NeBot gives monotonicity); so $\\sum_j(1-\\limsup_G \\overline N_j/T)=q-\\sum_j\\limsup_G\\le 2-2g$. "
  "If $F=\\bot$ (e.g. $E_\\delta\\supset(r_1,R)$, possible if $\\gamma$ diverges only at 0) the hypothesis is vacuous and the conclusion can fail, so NeBot must be in the Lean statement."),
 missing_hypothesis=None,stated_elsewhere="Complement of E_delta accumulating at R follows from gamma >= 0 and int^R gamma = infinity (A7, I3).",counterexample=None,checks=[],
 passes=dict(restate="eps->0 along F, F<=G (r->R^-), F NeBot, 0<=Nbar_j/T<=B, T>0: (q-2+2g) T <= sum Nbar_j + eps T eventually along F  ==>  sum_j (1 - limsup_G Nbar_j/T) <= 2-2g.",
  attack="F = bot breaks it; unbounded ratios break limsup arithmetic in Lean (junk values); both excluded by the stated assumptions.",
  proof_steps="divide by T>0: OK; limsup of sum <= sum of limsups: OK (bounded); limsup monotone in F<=G: OK (NeBot, bounded).",
  hypothesis_ledger="T>0 eventually is needed for the division; include it.",cross_statement="The paper's use (Thm 4.2 -> Thm III) also needs the O-terms to be o(T), supplied by the Thm III growth hypothesis (see C36/C50)."),
 alternate_readings=[],prover_hint="prove",prover_note="Filter.limsup_le_limsup + limsup_add_le (IsBoundedUnder from the bound) + Filter.limsup_le_limsup_of_le for F<=G with NeBot; require T>0 eventually.",
 new_claim_suggested=None))
R.append(dict(claim_id="C50",outcome="NO_DEFECT_FOUND",error_detected=False,confidence=0.6,severity=None,category=None,
 defect_location=None,exact_quote=None,
 evidence=("Chain: Theorem 4.1 + lower bound on $T(r,\\mathscr R)$ (Theorem 4.2) + C49. The paper's lower bound (C33) is false, but "+JENSEN+
  " Then as in C36: the hypothesis forces $T_{f,\\omega}\\to\\infty$ under reading A7 (bounded $T$ would force $\\gamma$ bounded near $R$), handles the mixed-sign error terms (positive combination $\\le(1+\\delta/2)(a+b+c)+O(1)$), and the non-exceptional set accumulates at $R$; C49 then gives $\\sum\\overline\\delta\\le2-2g$. "
  "Sanity for $g\\ge2$: the conclusion $\\sum\\overline\\delta\\le 2-2g<0$ with $\\overline\\delta\\ge0$ means no $f$ can satisfy the hypothesis; e.g. a covering $\\mathbb D\\to\\mathscr R$ has $T\\asymp\\log\\frac1{1-r}$, and then $\\log\\gamma/T\\to0$ would force $\\gamma\\le(1-r)^{-1/2}$ eventually, integrable: consistent, the hypothesis fails. "
  "Dependency caveat (C43): the $(2-2g)T$ term in the proof of Thm 4.1 is bounded in the wrong direction as written; repairable to an equality (see C48). The normalisation $\\int_{\\mathscr R}\\omega=1$ (I4) is needed for Gauss-Bonnet to give $2-2g$."),
 missing_hypothesis=None,stated_elsewhere="A7/I3/I4 implicit assumptions.",counterexample=None,checks=["checks/C33_scaled_poincare.py","checks/C37_disc_identity.py"],
 passes=dict(restate="Under Thm II hyps, -C<=K<=0 and limsup (C r^2/||S||_{r,inf} + log(gamma ||S||_{r,sup}))/T_{f,omega} = 0: sum_j delta_bar_f(a_j) <= 2-2g.",
  attack="g>=2 covering map: hypothesis not satisfiable, no contradiction. gamma diverging only at 0 (uncharitable) would allow f(z)=z on D, g=0, three omitted values: sum=3>2.",
  proof_steps="Thm 4.1 (C43 direction GAP, fillable); Thm 4.2 via C33 (WRONG, replaceable by Jensen); divide by T (C49 OK).",
  hypothesis_ledger="-C<=K<=0 used for the T(r,R) bound only; the growth hypothesis kills the error terms and forces T->infty.",
  cross_statement="The power -1 on ||S||_inf in the Thm III hypothesis mirrors C33's (wrong) derivation; the term actually needed is only log(1/||S||_inf), so the hypothesis is stronger than necessary: not an error."),
 alternate_readings=["gamma locally integrable, divergent at R: holds.","gamma divergent only at 0: false (uncharitable)."],
 prover_hint="unclear",prover_note="Not formalisable at this level; informal proof via Thm 4.1 + Jensen bound on T(r,R) + C49.",
 new_claim_suggested=None))
out=os.path.join(AD,'audit','adversary_b6.json')
json.dump({"reviews":R},open(out,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
print("wrote",out,len(R))
