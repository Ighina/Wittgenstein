import json, os
AD = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
paper = open(os.path.join(os.path.dirname(AD), 'paper.md'), encoding='utf8').read()
H1 = ("By the Leray spectral sequence for $H_{g,n}\\to H_g$: $E_2^{1,0}=H^1(H_g,\\mathbb Q)=0$ (rationally $H^\\bullet(H_g)=\\mathbb Q$) and "
      "$E_2^{0,1}=H^0(H_g,H^1(F(C,n)))=(V_1^{\\oplus n})^{\\Delta_g}=0$ (the hyperelliptic involution acts by $-1$ on $V_1$). "
      "So $H^1(H_{g,n},\\mathbb Q)=0$ for every $n$, and the $t^1$-coefficient of every $h_\\lambda=\\sum_i[H^i(H_{\\infty,n})\\otimes_{S_n}\\sigma_\\lambda]t^i$ must vanish under any sign convention. ")
R = []
R.append(dict(claim_id="C36", outcome="NO_DEFECT_FOUND", error_detected=False, confidence=0.7, severity=None, category=None,
 defect_location=None, exact_quote=None,
 evidence="The threshold $n<10$ agrees with the paper's own inputs. The first non-Tate piece is $S_{a-b+2}(-b)$, and $s_{a-b+2}>0\\iff a-b\\ge 10$. Thm 3.13 gives $H^2(M_2,V_{10,0})\\cong S_{12}(-1)$ with $|\\lambda|=10$, so the first such piece appears in $M_{2,10}$. Thm 3.13 also excludes $a+b\\in\\{8,12\\}$ from the Tate case. Table 1 is missing from the manuscript, so the claim that there is 'no room for extensions' when $n<6$ cannot be checked. Table 2 does put two weights in one group (e.g. $(L^5+L^3)t^5$ for $\\lambda=(4)$), and $\\mathrm{Ext}^1(\\mathbb Q(-5),\\mathbb Q(-3))\\ne0$. So the 'direct sum' conclusion needs the Leray splitting to hold as MHS, not only Table 1. This is a gap, not a finding.",
 missing_hypothesis=None, stated_elsewhere=None, counterexample=None, checks=[],
 passes=dict(restate="H(H_{inf,n}) is mixed Tate and split; H(M_{2,n}) is Tate iff n<10; split for n<6.",
             attack="Compared the first cusp-form contribution with Thm 3.13 and 3.11: consistent.",
             proof_steps="read off from Table 1 (missing): GAP",
             hypothesis_ledger="relies on Leray degeneration and splitting as MHS",
             cross_statement="consistent with 3.11-3.13 and with 'f polynomial for |lambda|<10'"),
 alternate_readings=[], prover_hint="unclear", prover_note="Not formalizable; depends on the missing Table 1 and on Hodge theory.", new_claim_suggested=None))
R.append(dict(claim_id="C37", outcome="NO_DEFECT_FOUND", error_detected=False, confidence=0.6, severity=None, category=None,
 defect_location=None, exact_quote=None,
 evidence="This is a citation of [BDPW23, Rem. 10.0.12], and the source cannot be checked here. Internally it is consistent: Table 4 uses the common denominator $(1-Lt)(1+Lt)$. That is a product of allowed factors ($k=1$ and $1-Lt$) of degree $2\\le|\\lambda|$. The Table 3 rows (|lambda|<4) are polynomials.",
 missing_hypothesis=None, stated_elsewhere=None, counterexample=None, checks=["checks/C38_C41_table4.py"],
 passes=dict(restate="sum_i [H^i(H_inf,V_lambda)] t^i is rational in Lt, with denominator a product of (1+L^k t^k) and (1-Lt), of degree <= |lambda|.",
             attack="compared with the denominators of Tables 3 and 4", proof_steps="citation only",
             hypothesis_ledger="none", cross_statement="consistent with the Table 4 denominator"),
 alternate_readings=[], prover_hint="unclear", prover_note="Citation; cannot be proved from the paper.", new_claim_suggested=None))
R.append(dict(claim_id="C38", outcome="NO_DEFECT_FOUND", error_detected=False, confidence=0.6, severity=None, category=None,
 defect_location=None, exact_quote=None,
 evidence="No nonzero Table 4 numerator is divisible by $(1-Lt)(1+Lt)$: the sympy remainder is nonzero, e.g. $N_{(3,1)}(t=1/L)=L^{-2}\\ne0$. So those $h_\\lambda$ really are non-polynomial. But Table 4 itself lists $h_{(2,1^2)}=h_{(1^4)}=h_{(2,1^3)}=h_{(1^5)}=0$, and these are polynomials. Read literally as 'for every lambda with |lambda|>=4', the sentence is false. Read as intended, it is true: 'for |lambda|>=4, h_lambda is in general a genuine rational function', in contrast with 'always a polynomial for |lambda|<4'. The paragraph opens with 'h_lambda is generally not a polynomial'. Only the uncharitable reading fails, so this is not a finding.",
 missing_hypothesis=None, stated_elsewhere=None, counterexample="Literal reading only: lambda=(2,1,1), h_lambda=0 (Table 4).", checks=["checks/C38_C41_table4.py"],
 passes=dict(restate="h_lambda is a polynomial for |lambda|<4 and not a polynomial for |lambda|>=4.",
             attack="divisibility of every Table 4 numerator; the zero rows",
             proof_steps="read off Table 4: OK for the nonzero rows", hypothesis_ledger="n/a",
             cross_statement="the zero rows of Table 4 against the universal wording"),
 alternate_readings=["universal: false (zero rows)", "generic ('not always a polynomial'): true"],
 prover_hint="refute",
 prover_note="If the frozen claim says that no Table 4 numerator is divisible by (1-Lt)(1+Lt), refute it with lambda=(2,1,1) (numerator 0). Restricted to the 8 nonzero rows it can be proved by evaluating at t=1/L or t=-1/L.",
 new_claim_suggested=None))
R.append(dict(claim_id="C39", outcome="NO_DEFECT_FOUND", error_detected=False, confidence=0.65, severity=None, category=None,
 defect_location=None, exact_quote=None,
 evidence="Sanity script: every term $L^a t^k$ satisfies $k\\le 2a\\le 2k$ (the weights of $H^k$ of a smooth variety lie in $[k,2k]$) and $k\\le \\mathrm{vcd}(M_{2,n})=4+n$. $f_{(1)}=1+Lt^2$ agrees with $H^\\bullet(M_2)=\\mathbb Q$ and $H^\\bullet(M_2,V_1)=0$. Top-weight classes $L^{3+n}$ in degree $3+n$ have ranks 1,0,3,15 for n=2,3,4,5. This matches the known top-degree rational homology of the tropical moduli space $\\Delta_{2,n}$ (Chan), quoted from memory, not re-derived. The stabilization patterns ((2)->(3)->(4)->(5), and (2,1^2)=(2,1^3)) look coherent. A full independent recomputation is not possible here.",
 missing_hypothesis=None, stated_elsewhere=None, counterexample=None, checks=["checks/C39_table2_sanity.py"],
 passes=dict(restate="f_lambda as tabulated for |lambda|<=5",
             attack="weight bounds, vcd bound, top-weight counts, the n=1 case",
             proof_steps="computation not shown: GAP",
             hypothesis_ledger="Leray degeneration (main theorem) and Table 1",
             cross_statement="consistent with 'Tate for n<10' and with the weight bounds"),
 alternate_readings=[], prover_hint="unclear", prover_note="Not formalizable; only the necessary-condition checks pass.", new_claim_suggested=None))
q40 = "1 − Lt + (L2 + L)t2 − (L3 + L2)t3 + L3t4 − L4t5"
R.append(dict(claim_id="C40", outcome="PROOF_DEFECT", error_detected=True, confidence=0.7, severity="minor",
 category="Cross-statement inconsistency",
 defect_location="Table 3, rows (2) and (3) (l. 398-408), against the definition of h_lambda in 4.3 (l. 350)",
 exact_quote=q40,
 evidence=H1 + "Table 3 gives $[t^1]h_{(2)}=-L$ and $[t^1]h_{(3)}=-L$. The script gives $[t^1]$ of the Poincare series of $H_{\\infty,2}$ and of $H_{\\infty,3}$ as $-L$. Moreover, $-L$ is not the class of any MHS. As defined, $h_\\lambda$ has effective coefficients, but Table 3 has negative coefficients throughout. Every other row follows a $(-1)^i$ sign pattern; row $(3)$ breaks it with $-L^5t^6$ (even degree, negative sign). So the charitable reading $h=\\sum(-1)^i[H^i]t^i$ also fails there, on top of the $t^1$ term. Either the tables use a convention the paper does not state, or the entries are wrong; note that the 4.2 text before 'said in the preceding paragraph' is visibly truncated. As written, the tables contradict the stated definition. Confidence is limited because the pattern is systematic and could be an undisclosed convention.",
 missing_hypothesis=None, stated_elsewhere=None,
 counterexample="lambda=(2): Table 3 gives -L as the coefficient of t, but H^1(H_{g,2},Q)=0.",
 checks=["checks/C40_degree1.py", "checks/C38_C41_table4.py"],
 passes=dict(restate="h_lambda = sum_i [H^i(H_{inf,n}) (x) sigma_lambda] t^i equals the Table 3 entries",
             attack="degree-1 cohomology via Leray; effectivity; (-1)^i parity", proof_steps="no computation shown",
             hypothesis_ledger="H*(H_g,Q)=Q; the hyperelliptic involution kills odd |mu|",
             cross_statement="Table 3 against the l.350 definition: WRONG; row (3) also breaks the (-1)^i pattern of the other rows"),
 alternate_readings=["literal definition: the t^1 coefficient must be 0, which fails",
                     "signed (-1)^i convention: the t^1 coefficient must still be 0, and -L^5t^6 breaks the parity"],
 prover_hint="unclear", prover_note="Not formalizable; the inconsistency rests on H^1(H_{g,n},Q)=0.", new_claim_suggested=None))
q41 = "1 − Lt + (L2 + L)t2 − L3t3 + L3t5 − (L5 + L4)t6 + L5t7"
R.append(dict(claim_id="C41", outcome="PROOF_DEFECT", error_detected=True, confidence=0.65, severity="minor",
 category="Cross-statement inconsistency",
 defect_location="Table 4, rows (4) and (5) (l. 410-425), against the definition of h_lambda (l. 350)",
 exact_quote=q41,
 evidence=H1 + "Expanding Table 4 gives $h_{(4)}=N/(1-L^2t^2)=1-Lt+(2L^2+L)t^2-2L^3t^3+(2L^4+L^3)t^4+(L^3-2L^5)t^5+(2L^6-L^4)t^6+\\dots$. Its $t^1$ coefficient is nonzero although $H^1(H_{g,4})=0$. Some coefficients also mix signs within one degree ($2L^6-L^4$), which no sign convention on effective classes can produce. The same happens for (5), (2^2), (3,1^2) and (2^2,1). This is the same systematic issue as C40 and may be an undisclosed convention. Every nonzero numerator is indeed not divisible by the denominator.",
 missing_hypothesis=None, stated_elsewhere=None,
 counterexample="lambda=(4): the t^1 coefficient of h_(4) is -L, but [H^1(H_{g,4}) (x) sigma_4] = 0.",
 checks=["checks/C38_C41_table4.py", "checks/C40_degree1.py"],
 passes=dict(restate="h_lambda (1-Lt)(1+Lt) for |lambda| in {4,5} equals the tabulated entries",
             attack="series expansion, effectivity, vanishing in degree 1", proof_steps="no computation shown",
             hypothesis_ledger="as C40", cross_statement="Table 4 against the definition: WRONG"),
 alternate_readings=["literal: fails", "(-1)^i convention: still fails (mixed-sign coefficients, t^1 term)"],
 prover_hint="unclear", prover_note="Not formalizable.", new_claim_suggested=None))
for r in R:
    if r['exact_quote']:
        assert r['exact_quote'] in paper, r['claim_id']
json.dump({"reviews": R}, open(os.path.join(AD, 'audit', 'adversary_F.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
print("ok")
