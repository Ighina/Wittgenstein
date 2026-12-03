import json, os
AD = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
paper = open(os.path.join(AD, '..', 'paper.md'), encoding='utf8').read()
out = "checks/C30_C33_a5_checks.py"
EMPTY = ("On $\\mathbb Z$, $0$ is a zero of $(\\beta\\mathbb Z,\\cdot)$ ($\\hat0\\cdot p=p\\cdot\\hat0=\\hat0$) and $t$ is a zero of $(\\mathbb Z,\\odot_t)$ "
         "(script: `t is absorbing for odot_t`), so $K(\\beta\\mathbb Z,\\cdot)=E(K(\\beta\\mathbb Z,\\cdot))=\\{\\hat0\\}$ and $E(K(\\beta\\mathbb Z,\\odot_t))=\\{\\hat t\\}$; "
         "since $cl(E(K(\\beta\\mathbb Z,+)))\\subseteq\\beta\\mathbb Z\\setminus\\mathbb Z$, the set $cl(E(K(\\beta\\mathbb Z,+)))\\cap E(K(\\beta\\mathbb Z,\\cdot))$ is EMPTY on $\\mathbb Z$ "
         "(and so is its image under Thm 3.4). The results of [4], [2,13] invoked here are about $\\mathbb N$.")
R = []
R.append(dict(claim_id="C30", outcome="NO_DEFECT_FOUND", error_detected=False, confidence=0.7, severity=None, category=None,
 defect_location=None, exact_quote=None,
 evidence="Under the intended reading (Rado family: every additively/multiplicatively PS set contains a member **of $\\mathcal F$**; $F_n\\cdot x_n$ means $F_n\\odot_t x_n$; $\\sigma_t$ = finite $\\odot_t$-products over increasing indices; '$\\subset A$' for the union of the sets) the Hindman-style induction is sound: $A^\\star\\in p$ is $\\oplus_t$-central hence additively PS (Thm 3.2 / translation), so $F_1\\subseteq A^\\star$ exists; $B=A^\\star\\cap\\bigcap_{f\\in F_1}f^{-1}A^\\star\\in p$; at stage $N$, $C$ is finite and $\\subseteq A^\\star$, so $D=A^\\star\\cap\\bigcap_{y\\in C}y^{-1}A^\\star\\in p$, and choosing $F_{N+1}\\subseteq D^\\star$, $x_{N+1}\\in D^\\star\\cap\\bigcap_{f}f^{-1}D^\\star$ keeps all three $\\sigma_t$-families inside $A^\\star$. "
  "Notes: (i) " + EMPTY + " Hence on $\\mathbb Z$ the hypothesis is never satisfied and Thm 4.5 is vacuously true. (ii) The literal Rado definition ('contains a member of $\\mathbb Z$') makes every family Rado and the theorem false in an $\\mathbb N$-analogue (take $\\mathcal F=\\{\\{s\\}\\}$, $s\\notin A$) - a typo, not a finding. (iii) The last sentence of the proof is garbled ('a sequence such that $\\sigma_t(\\langle x_n\\rangle_n)\\subset B$'). (iv) The l.267 definition of $\\sigma_t(\\langle A_n\\rangle)$ allows repeated indices and returns a set of sets; under the repeated-index reading the claim fails (e.g. $t=0$, $A$ = non-squares, which lies in every $p\\in K(\\beta\\mathbb N,\\cdot)$, while $x_1\\odot x_1$ is a square) - uncharitable reading.",
 missing_hypothesis=None, stated_elsewhere=None, counterexample=None, checks=[out],
 passes=dict(restate="t in Z, p in cl(E(K(bZ,oplus_t))) ∩ E(K(bZ,odot_t)); for A in p there are F_n in F and x_n with each F_n ⊆ A and sigma_t(x) ∪ sigma_t(F_n ⊙_t x_n) ∪ sigma_t(F_n) ⊆ A.",
  attack="On Z the hypothesis set is empty (absorbing element t); claim vacuous. N-analogue true.",
  proof_steps="A* in p OK; x^{-1}A* in p OK [HS 4.14]; F_1 ⊆ A* OK (A* oplus_t-central => +PS); B in p OK; induction OK (C finite, C ⊆ A*); 'F_{N+1} ∈ D*' should be ⊆ (notation); final sentence garbled (GAP, cosmetic).",
  hypothesis_ledger="cl(E(K(oplus_t))) used only to get Rado members; odot_t-idempotence used for A*; minimality unused.",
  cross_statement="Uses Thm 3.2 implicitly; consistent with Thm 3.4 (C21), which maps an empty set to an empty set on Z."),
 alternate_readings=["Rado: 'member of Z' (literal, every family Rado -> false in N-analogue) vs 'member of F' (intended, true)",
                     "sigma_t with repeated indices (false) vs increasing indices (true)",
                     "beta Z literal (vacuous) vs N-type setting (true)"],
 prover_hint="prove", prover_note="Standard Hindman induction with A* = {x in A : x^{-1}A in p}; on Z the hypothesis set is empty so it is vacuous.", new_claim_suggested=None))
R.append(dict(claim_id="C31", outcome="NO_DEFECT_FOUND", error_detected=False, confidence=0.6, severity=None, category=None,
 defect_location=None, exact_quote=None,
 evidence="Gap: the proof says the corollary 'follows from Theorem 4.5', but Thm 4.5's conclusion only gives products of the paired sets $F_n\\odot_t x_n$, not $f\\odot_t(x_1\\odot_t x_2)$ with one fixed $F$. Script: $t=0$, $F=\\{2\\}$, $x=(3,5)$: `F odot sigma(x) = {30} ; sigma(<F_n odot x_n>) = {10, 60, 6} ; contained: False`. The corollary is nevertheless true by a one-line variant of 4.5's proof: with $p'=\\tilde h(p)$ $\\odot_t$-idempotent and $A'=A+t$, choose $F\\subseteq A'^\\star$ (Rado), $B=A'^\\star\\cap\\bigcap_{f\\in F}f^{-1}A'^\\star\\in p'$ and take $\\sigma_t(x)\\subseteq B$. So a fillable gap, not an error. Also $t$ is unbound in the statement ('Let $t\\in\\mathbb Z$' missing). " + EMPTY + " So on $\\mathbb Z$ the corollary is vacuous.",
 missing_hypothesis=None, stated_elsewhere=None, counterexample=None, checks=[out],
 passes=dict(restate="t in Z, p in cl(E(K(bZ,+))) ∩ E(K(bZ,·)), A in p: exists F in F and x with F ∪ sigma_t(x) ∪ F ⊙_t sigma_t(x) ⊆ A + t.",
  attack="Vacuous on Z; N-analogue true by direct argument.",
  proof_steps="h~(A)=A+t in h~(p) OK; h~(p) in target set OK (Thm 3.4); 'follows from Thm 4.5' GAP (4.5 gives F_n ⊙ x_n only).",
  hypothesis_ledger="All hypotheses used via Thm 3.4; t free variable.",
  cross_statement="Conclusion is not a special case of Thm 4.5's conclusion."),
 alternate_readings=[], prover_hint="prove", prover_note="Do not derive from 4.5's statement; redo: F ⊆ A'*, then sigma_t(x) inside A'* ∩ ⋂ f^{-1}A'*.",
 new_claim_suggested=None))
R.append(dict(claim_id="C32", outcome="NO_DEFECT_FOUND", error_detected=False, confidence=0.8, severity=None, category=None,
 defect_location=None, exact_quote=None,
 evidence="The statement is true (and the t-part is trivial): $h(x)=x-t$ is an iso $(\\mathbb Z,+,\\cdot)\\to(\\mathbb Z,\\oplus_{-t},\\odot_{-t})$, and $t+FS_{-t}(\\langle u_n-t\\rangle)=FS(\\langle u_n\\rangle)$, $t+\\sigma_{-t}(\\langle v_n-t\\rangle)=FP(\\langle v_n\\rangle)$ (script, 200 random checks: OK). So the conclusion reduces to Bergelson-Hindman's monochromatic $FS(x)\\cup FP(w)$ (on $\\mathbb N\\subset\\mathbb Z$, injective sequences) and holds for EVERY $t$; hence 'infinitely many $t$' is true. Without injectivity it is trivial (constant sequences $x_n=w_n=0$, $y_n=z_n=-t$ give the set $\\{0\\}$). 'three sequences' lists four (typo). The written proof has defects at l.257-259, reported on C33.",
 missing_hypothesis=None, stated_elsewhere=None, counterexample=None, checks=[out],
 passes=dict(restate="For every finite colouring of Z there are t and sequences x,y,z,w with FS(x) ∪ FP(w) ∪ (t+FS_{-t}(y)) ∪ (t+sigma_{-t}(z)) monochromatic; infinitely many such t.",
  attack="Degenerate (constant) sequences make it trivial; injective reading reduces to Bergelson-Hindman for every t.",
  proof_steps="see C33", hypothesis_ledger="none", cross_statement="Proof relies on a p from a set that is empty on Z (see C33)."),
 alternate_readings=["non-injective sequences: trivially true", "injective sequences: true via Bergelson-Hindman on N, every t works"],
 prover_hint="prove", prover_note="Reduce via u_n - t, v_n - t to monochromatic FS ∪ FP (or constant sequences if injectivity is not required).", new_claim_suggested=None))
q33 = "(t + FS_{-t}(\\langle y_n \\rangle_n)) \\cup (t + \\sigma_{-t}(\\langle z_n \\rangle_n)) \\subseteq A-t"
R.append(dict(claim_id="C33", outcome="PROOF_DEFECT", error_detected=True, confidence=0.75, severity="minor", category="Invalid inference",
 defect_location="proof of Theorem 4.7, l. 259 (second paragraph), and l. 257",
 exact_quote=q33,
 evidence="$\\tilde h(p)=p-t$ and $A-t=h(A)\\in\\tilde h(p)$. Idempotence of $\\tilde h(p)$ for $\\oplus_{-t}$ / $\\odot_{-t}$ gives $FS_{-t}(y)\\cup\\sigma_{-t}(z)\\subseteq A-t$, i.e. $(t+FS_{-t}(y))\\cup(t+\\sigma_{-t}(z))\\subseteq A$ - not $\\subseteq A-t$ as written (that would need $FS_{-t}(y)\\subseteq A-2t$). Script ($t=3$, $A=FS(1,2,4)$, $y=u-t$): `FS_{-t}(y) subset A-t: True | t+FS_{-t}(y) subset A: True | t+FS_{-t}(y) subset A-t (paper): False`. As written the four pieces lie in $A$, $A$, $A-t$, $A-t$, so monochromaticity does not follow; the correct inclusion is $\\subseteq A$, a local repair. Also l.257 invokes Thm 3.4 with $\\oplus_t,\\odot_t$ although $h=h_{-t}$ (should be $\\oplus_{-t},\\odot_{-t}$). More fundamental: " + EMPTY + " So 'Let $p\\in cl(E(K(\\beta\\mathbb Z,+)))\\cap E(K(\\beta\\mathbb Z,\\cdot))$' picks from an empty set on $\\mathbb Z$; the argument is repairable by taking $p$ on $\\mathbb N$ (Bergelson-Hindman) and pushing it into $\\beta\\mathbb Z$, under which reading only the $A-t$ slip remains.",
 missing_hypothesis=None, stated_elsewhere=None, counterexample="t=3, A=FS(1,2,4), y_n=u_n-3: t+FS_{-t}(y)=A, not contained in A-3", checks=[out],
 passes=dict(restate="From p (idempotent in both senses), q ∈ E(K(+)) with A∈q, t ∈ A*, derive FS(x) ⊆ A∩(A−t), (t+FS_{-t}(y)) ∪ (t+σ_{-t}(z)) ⊆ A−t, FP(w) ⊆ A.",
  attack="Computed: inclusion into A−t is false; correct target is A.",
  proof_steps="choose p: WRONG on Z (empty set) / OK on N; q with A∈q OK; A*∈q OK; h iso OK; Thm 3.4 index ⊕_t: WRONG sign (should be -t); A−t∈h~(p) OK; FS(x)⊆A∩(A−t) OK; (t+...)⊆A−t WRONG (should be ⊆A); FP(w)⊆A OK.",
  hypothesis_ledger="t ∈ A* never actually used (any t works); q only used for FS(x).",
  cross_statement="Relies on Thm 3.4 (C21) and on the non-emptiness from [4] asserted at l.165, which holds for N but not for Z."),
 alternate_readings=["A−t meaning h(A)={a−t}: the step gives t+...⊆A, still not ⊆A−t"],
 prover_hint="refute", prover_note="Refute the written inclusion ⊆ A−t with t=3, A=FS(1,2,4); the corrected inclusion ⊆ A holds.",
 new_claim_suggested=None))
q52 = "every member of the idempotents of \\((\\beta S, \\cdot)\\) contains an \\(IP\\) set"
R.append(dict(claim_id="C52", outcome="COUNTEREXAMPLE", error_detected=True, confidence=0.7, severity="minor", category="Counterexample",
 defect_location="Section 2.1, l. 73", exact_quote=q52,
 evidence="Def 2.1 (l.63) requires an IP set to be $FS$ of an **injective** sequence. Principal idempotents: in $(\\mathbb Z,+)$ the principal ultrafilter $\\hat0$ is idempotent and $\\{0\\}\\in\\hat0$ contains no IP set; in $(\\mathbb Z,\\cdot)$ the same holds for $\\hat0$ and $\\hat1$. This is load-bearing in this paper: on $\\mathbb Z$, $0$ is a multiplicative zero, so $E(K(\\beta\\mathbb Z,\\cdot))=\\{\\hat0\\}$ - the very idempotent class used in Thm 4.7 ('there exists $\\langle w_n\\rangle$ with $FP(\\langle w_n\\rangle)\\subseteq A$'). The standard fact (Hindman-Strauss Thm 5.8) gives $FP$ of a possibly non-injective sequence, or an injective one for nonprincipal idempotents. Correct statement: every member of a nonprincipal idempotent contains an IP set.",
 missing_hypothesis="idempotent nonprincipal (or IP sets without injectivity)", stated_elsewhere=None,
 counterexample="S=(Z,+), p = principal ultrafilter at 0, A={0}", checks=[out],
 passes=dict(restate="For every idempotent p of beta S and every A in p, A contains FS/FP of an injective sequence.",
  attack="Principal idempotents at idempotent elements of S.", proof_steps="no proof (cited folklore)",
  hypothesis_ledger="nonprincipality missing", cross_statement="Def 2.1 injectivity vs l.73; E(K(betaZ,·))={0^}."),
 alternate_readings=["IP without injectivity: true", "idempotents read as nonprincipal: true"],
 prover_hint="refute", prover_note="Witness: S=(Z,+), p = principal ultrafilter at 0, A={0}; an injective FS set cannot fit in a singleton.", new_claim_suggested=None))
R.append(dict(claim_id="C53", outcome="NO_DEFECT_FOUND", error_detected=False, confidence=0.85, severity=None, category=None,
 defect_location=None, exact_quote=None,
 evidence="(i) PS iff in some $p\\in K(\\beta S)$: Hindman-Strauss Thm 4.40. (ii) thick iff $\\overline A$ contains a left ideal of $\\beta S$, (iii) syndetic iff $\\overline A$ meets every left ideal: HS Thm 4.48, with exactly the paper's Def 2.3 conventions ($Fx\\subseteq A$, $x^{-1}A=\\{y:xy\\in A\\}$). '$L\\subseteq A$' / '$L\\cap A$' must be read with $\\overline A$ (notation). The $p$-lim description of $\\tilde f$ is correct. Sanity on $(\\mathbb Z,\\cdot)$: $\\{0\\}$ is thick, syndetic and PS, $K=\\{\\hat0\\}$, every left ideal contains $\\hat0$ - consistent.",
 missing_hypothesis=None, stated_elsewhere=None, counterexample=None, checks=[],
 passes=dict(restate="Standard characterisations of PS/thick/syndetic via beta S.", attack="Checked degenerate (Z,·) with zero: consistent.",
  proof_steps="cited [15]", hypothesis_ledger="none", cross_statement="Consistent with Def 2.3."),
 alternate_readings=["L ⊆ A read as L ⊆ cl(A)"], prover_hint="prove", prover_note="HS Thms 4.40 and 4.48.", new_claim_suggested=None))
R.append(dict(claim_id="C41", outcome="NO_DEFECT_FOUND", error_detected=False, confidence=0.85, severity=None, category=None,
 defect_location=None, exact_quote=None,
 evidence="Reading $U\\models\\varphi$ as 'every $A\\in U$ contains a solution' (equivalent to the nonstandard definition of [8] by saturation). Proof: given $A\\in U$ let $C=\\{a\\in A:\\exists y\\in A^m,\\ y_1=a,\\ g(y)=0\\}$. If $C\\notin U$ then $A\\setminus C\\in U$ contains a $g$-solution $y$, whose $y_1\\in C$ by definition - contradiction. So $C\\in U$, and $C$ contains an $f$-solution $x$; $x_1\\in C$ yields $y$ in $A$ with $y_1=x_1$. Hence the lemma holds. Notational only: $f_1$ vs $f$, $\\models$ undefined in the paper, stated for $\\beta\\mathbb N$ but used on $\\beta\\mathbb Z$ (same argument).",
 missing_hypothesis=None, stated_elsewhere=None, counterexample=None, checks=[],
 passes=dict(restate="If every member of U contains a solution of f=0 and every member contains a solution of g=0, then every member contains solutions of both sharing x1=y1.",
  attack="Tried the weak combinatorial reading; the short proof above shows it holds.", proof_steps="cited; independent proof given",
  hypothesis_ledger="ultrafilter dichotomy (A or complement) is the key", cross_statement="Used in Thm 4.10 with U from a set that is empty on Z (see C33) - not this claim's defect."),
 alternate_readings=["nonstandard (u-equivalent generators) and combinatorial readings coincide"],
 prover_hint="prove", prover_note="Set C of first coordinates of g-solutions in A; ultrafilter dichotomy.", new_claim_suggested=None))
for r in R:
    if r["exact_quote"]:
        assert r["exact_quote"] in paper, r["claim_id"]
json.dump({"reviews": R}, open(os.path.join(AD, "audit", "adversary_a5.json"), "w", encoding="utf8"), ensure_ascii=False, indent=1)
print("written", len(R))
