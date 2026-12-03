import json, os
base = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
paper = open(os.path.join(base, 'paper.md'), encoding='utf8').read()
L = paper.split('\n')
q36 = L[514].rstrip('\r')
q37 = L[529].rstrip('\r')
q38 = "∑_{j ∈ I₀ ⊔···⊔ Iₘ} (ℝ·[wⱼ] + ℝ·[√−1 wⱼ])"
q39 = L[545].rstrip('\r')
for q in [q36, q37, q38, q39]:
    assert q in paper, q

R = []
R.append(dict(claim_id="C32", outcome="NO_DEFECT_FOUND", error_detected=False, confidence=0.95, severity=None, category=None,
 defect_location=None, exact_quote=None,
 evidence="Script `checks/C32_C34_constants.py`: $\\frac{be}{2\\pi i}(2\\pi i)^n(e-1)^n r=b(2\\pi i)^{n-1}e(e-1)^n r$ (residual 0 for n=1..5; identically 0). Also checked the preceding step: $c_{i,j}(-1)^{i+j}i!j!=b_{i,j}e$ whenever $i+j=n-1$ (exponent $n-1+i+j=2(n-1)$ even), OK for all $n\\le7$; and (2.16) agrees with l.392 + l.378: $\\frac{(2\\pi i)^n}{e-1}(e-1)^{n+1}r=(2\\pi i)^n(e-1)^n r$.",
 missing_hypothesis=None, stated_elsewhere=None, counterexample=None, checks=["checks/C32_C34_constants.py"],
 passes=dict(restate="Field identity in C after (2.15)->(2.16), n>=1.", attack="symbolic + n=1..5; previous step c_ij simplification also checked.",
  proof_steps="cancel 2πi: OK", hypothesis_ledger="2πi ≠ 0 only.", cross_statement="(2.16) at l.358 consistent with l.378/l.392."),
 alternate_readings=[], prover_hint="prove", prover_note="field_simp / ring after writing (2πi)^n = (2πi)*(2πi)^(n-1) for n≥1.", new_claim_suggested=None))

R.append(dict(claim_id="C34", outcome="NO_DEFECT_FOUND", error_detected=False, confidence=0.9, severity=None, category=None,
 defect_location=None, exact_quote=None,
 evidence="n=2,e=3,i=0,j=n-1-i=1: $b_{0,1}=(-1)^{0+1+1}=1$; $(2\\pi i)^{1}\\cdot3\\cdot2^2=24\\pi i$; $g=D$, $r_{1\\cdot D}=1$; so $\\tilde f=\\frac{U_{1,\\gamma}}{24\\pi\\sqrt{-1}}D$, and with $Q=\\begin{pmatrix}0&1\\\\-1&0\\end{pmatrix}$, $U_{1,\\gamma}=\\int_{\\gamma_1}\\omega\\,\\overline{\\int_{\\gamma_2}\\omega}-\\int_{\\gamma_2}\\omega\\,\\overline{\\int_{\\gamma_1}\\omega}$, matching l.261 once the OCR-lost overlines are restored. Degrees: deg f~ = e(n-i)-(n+1)=3 = deg D. Script `checks/C32_C34_constants.py`: `C34: b_{0,1}= 1  constant = 24*I*pi  equals 24*pi*I: True`.",
 missing_hypothesis=None, stated_elsewhere="overlines lost in OCR on l.261 (notation.md)", counterexample=None, checks=["checks/C32_C34_constants.py"],
 passes=dict(restate="Specialisation of (2.10) to n=2,e=3,i=0,g=D gives constant 24π√−1 and μ = U_{1,γ}/(24π√−1).", attack="recomputed b_{0,1}, constant, degrees, r_D=1.",
  proof_steps="specialise (2.10): OK; U_{1,γ} from Q: OK (with bars)", hypothesis_ledger="r_{fg}=r_D=1≠0 satisfies Thm 2.3's non-Jacobian hypothesis.",
  cross_statement="Inherits whatever is wrong in Thm 2.3 (C24) itself, but the arithmetic specialisation is right; for elliptic curves |I_0|=1 so the single-functional gap of C24 does not bite. Symbol μ overloaded with dim H_prim (=2 here): notation only."),
 alternate_readings=["Literal OCR l.261 without overlines gives numerator 0 (ω1ω2−ω2ω1); charitable reading restores bars per l.222."],
 prover_hint="prove", prover_note="norm_num on (-1)^(0+1+1)*(2πi)*3*2^2 = 24πi.", new_claim_suggested=None))

R.append(dict(claim_id="C35", outcome="NO_DEFECT_FOUND", error_detected=False, confidence=0.6, severity=None, category=None,
 defect_location=None, exact_quote=None,
 evidence="Checked against independent facts: the primitive lattice is the orthogonal complement of the primitive class $h^m$ (norm $e$) in the unimodular lattice $H_{2m}(X,\\mathbb Z)$, so its discriminant is $\\pm e$ (n=1: $A_{e-1}$, det $e$; quadric surface: $\\langle -2\\rangle$). The 'anisotropic' clause literally fails for $v=0$; charitable reading is $v\\neq0$ (not a finding). The block form $P_0\\oplus\\bigoplus\\begin{pmatrix}0&d_i\\\\d_i&0\\end{pmatrix}$ is NOT available for arbitrary integral symmetric lattices (e.g. Gram $\\begin{pmatrix}0&2\\\\2&2\\end{pmatrix}$ or the odd unimodular $\\begin{pmatrix}0&1\\\\1&1\\end{pmatrix}$ admit no such basis), so existence of a standard basis rests on the cited [4, p.485] for these specific lattices; known cases (A_{e-1}, -E6, cubic fourfold A2+E8^2+U^2) fit. Cited, not proved here.",
 missing_hypothesis=None, stated_elsewhere=None, counterexample=None, checks=[],
 passes=dict(restate="For n=2m+1, primitive H_{2m}(X,Z)_0 with intersection form: symmetric, nondegenerate, det ±e, and admits a basis with matrix P_0 ⊕ hyperbolic-type blocks, P_0 anisotropic.",
  attack="n=1 (e points): A_{e-1}, det e, positive definite so P_0 = whole matrix; quadric surface; general-lattice counterexamples to block form exist but none found for these lattices.",
  proof_steps="cited [4, Prop 7.1], [4, p.485]: not checkable here", hypothesis_ledger="n odd, smooth X, e>1.",
  cross_statement="det ±e ≠ ±1 means P is not unimodular; this is what breaks C36 (P used where P^{-1} is needed)."),
 alternate_readings=["'for any integral vector v' read as 'any nonzero integral v'"],
 prover_hint="unclear", prover_note="Not formalisable here; the block-form decomposition is lattice-specific and cited.", new_claim_suggested=None))

R.append(dict(claim_id="C36", outcome="PROOF_DEFECT", error_detected=True, confidence=0.85, severity="critical", category="Misapplied result",
 defect_location="§2.4, definition of U_{k,γ} for odd n (l. 515) and 'the same argument' (l. 519), which reuses the identification ω ↦ Σ(∫_{γ_i}ω)γ_i of l. 459",
 exact_quote=q36,
 evidence="The proof of Thm 2.3 (l.456-472) identifies $\\mathcal C(\\omega,\\bar\\omega)=\\int_X\\omega\\wedge\\bar\\omega$ with $p^T M\\bar p$, $p_i=\\int_{\\gamma_i}\\omega$, $M=(\\gamma_i\\cdot\\gamma_j)$. In general Poincaré duality gives $\\int_X\\alpha\\wedge\\beta=p^T M^{-T}q$. For $M=Q$ the two agree because $Q^{-T}=Q$; for odd $n$ the matrix $P$ is symmetric with $\\det P=\\pm e$ (C35), so $P^{-1}\\neq P$ whenever $e>1$ ($\\det P^2=e^2\\neq1$). Hence $U_{k,\\gamma}$ defined with $P$ (l.515) is not $\\int_X\\varphi_{\\mathbb C}(U_k)\\wedge\\overline{\\varphi_{\\mathbb C}(U_k)}$ and the 'same argument' yields the wrong $\\tilde f$.\n\nConcrete witness (allowed: $m\\ge0$, l.474): $n=1$, $e=3$, $X$ = 3 points, $H_0(X,\\mathbb Z)_0$ basis $\\gamma_1=p_1-p_2,\\gamma_2=p_2-p_3$, $P=\\begin{pmatrix}2&-1\\\\-1&2\\end{pmatrix}$ (det 3 = e). Script `checks/C36_P_vs_Pinv.py`:\n```\nomega=(1,-1,0): true= 2  paper= 14  P^-1 version= 2\nomega=[4 + 2*I, -3*I, -4 + I]: int omega^conj(omega)=46, paper p^T P pbar=154, p^T P^-1 pbar=46\nEven case check: Q^{-T} == Q ? True\n```\nSo the paper's $U_{k,\\gamma}$ is off by a factor (7 in the first instance) and $\\varphi_{\\mathbb C}(y^m\\tilde f)$ cannot equal $\\overline{\\varphi_{\\mathbb C}(U_k)}$. Secondary: the single-functional gap of C24 (only $\\mathcal C(\\varphi(U_k),\\cdot)$ is matched, while $\\overline{\\varphi(U_k)}$ lies in a space of dimension $|I_i|$) is aggravated here, e.g. n=1 has $|I_0|=e-1$.",
 missing_hypothesis=None, stated_elsewhere=None,
 counterexample="n=1, e=3: X=3 points, γ1=p1−p2, γ2=p2−p3, P=[[2,−1],[−1,2]]; ω=(1,−1,0): ∫ω∧ω̄=2 but Σ∫γiω·P_ij·conj∫γjω=14.",
 checks=["checks/C36_P_vs_Pinv.py"],
 passes=dict(restate="For n=2m+1, U_k in (2.18), define U_{k,γ}=Σ_{ij}∫γiφ(U_k)(γi•γj)conj∫γjφ(U_k) and f̃ by (2.10); claim φ_C([y^{n-1-i}f̃])=conj φ_C([U_k]).",
  attack="n=1, e=3 (points): computed ∫ω∧ω̄ vs paper's period formula: mismatch.",
  proof_steps="diagram l.446-460 transplanted with P: WRONG (needs P^{-T}=P, false as det P=±e); Lemma 2.5 step: same as C24 (GAP: one functional only); final solve for h: OK given previous",
  hypothesis_ledger="det P = ±e (C35) is exactly what makes the even-case identification fail; n odd, e>1.",
  cross_statement="C35 (det ±e) contradicts the identity P^{-1}=P implicitly needed to reuse the n-even proof with P in place of Q."),
 alternate_readings=["If (γi•γj) were read as the dual (cohomological) Gram matrix P^{-1}, the scalar would be right, but l.507-515 use the homology standard basis γ of C35 and the matrix P.", "⌊|Iₘ| + 1/2⌋ read as ⌊(|I_m|+1)/2⌋ (charitable); the defect is independent of this."],
 prover_hint="refute", prover_note="Witness n=1,e=3: P=[[2,-1],[-1,2]], ω=(1,-1,0): p^T P p = 14 ≠ 2 = Σ|ω(p)|²; abstractly P^{-1}≠P since det P=3.",
 new_claim_suggested="Step of C36: 'for odd n, ∫_X ω∧ω̄ = Σ_{ij}∫γiω (γi•γj) conj∫γjω' (false; correct with (P^{-1})_{ij})."))

common37 = ("Theorem 2.3 asserts $\\overline{\\varphi_{\\mathbb C}(y^if_j)}=\\varphi_{\\mathbb C}(y^{n-1-i}\\tilde f_j)$, so with $v=\\varphi_{\\mathbb C}(y^if_j)$, $w_j=(v+\\bar v)/2$ is real. Then $\\overline{\\sqrt{-1}w_j}=-\\sqrt{-1}w_j$: it is purely imaginary and not in $H^{n-1}_{prim}(X,\\mathbb R)$. $\\mathbb R w_j+\\mathbb R\\sqrt{-1}w_j=\\mathbb C w_j$, and $\\sum_j\\mathbb C w_j$ is a complex subspace, while the real cohomology is not stable under $\\sqrt{-1}$ (it meets $\\sum_j\\mathbb Cw_j$ only in $\\sum_j\\mathbb Rw_j$, real dim $g<\\mu$). The correct second generator is $\\mathrm{Re}(\\sqrt{-1}v)=\\sqrt{-1}(v-\\bar v)/2$, i.e. $\\sqrt{-1}(y^if_j-y^{n-1-i}\\tilde f_j)/2$, not $\\sqrt{-1}\\,w_j$. Script `checks/C37_imaginary.py` (model $\\mathbb C^2$, componentwise conjugation, $v=(1,i)$):\n"
 "```\nw = [1.+0.j 0.+0.j]  real?  True\nsqrt(-1) w = [0.+1.j 0.+0.j]  real?  False\nrank of [RHS | H_R] (=2 iff equal): 3\ncorrect second generator Re[sqrt(-1) v] = [ 0.+0.j -1.+0.j]  real? True\n```")

R.append(dict(claim_id="C37", outcome="COUNTEREXAMPLE", error_detected=True, confidence=0.88, severity="critical", category="Invalid inference",
 defect_location="Corollary 2.7, n even, display after (2.19) (l. 530)", exact_quote=q37, evidence=common37,
 missing_hypothesis=None, stated_elsewhere=None,
 counterexample="Any n even, e.g. n=2 elliptic curve: w=(v+v̄)/2 real, √−1·w purely imaginary, so √−1·w ∉ H^1(X,ℝ); in the ℂ² model v=(1,i): ℝw+ℝ(iw)=ℂ·(1,0) ≠ ℝ².",
 checks=["checks/C37_imaginary.py"],
 passes=dict(restate="For n even: φ_C^{-1}P(H_prim(X,ℝ)) = Σ_j (ℝ[w_j] + ℝ[√−1 w_j]), w_j=(y^if_j+y^{n−1−i}f̃_j)/2.",
  attack="Granting Thm 2.3, w_j is conjugation-fixed, so √−1 w_j is anti-fixed; RHS = ℂ-span of the w_j, not a real form.",
  proof_steps="'immediate from Thm 2.3': w_j real OK; √−1 w_j real WRONG", hypothesis_ledger="Uses Thm 2.3 (C24) as given; defect independent of C24's own gap.",
  cross_statement="Contradicts l.266 (conj is the real structure): real classes are conj-fixed, √−1·(real) is not."),
 alternate_readings=["If '[√−1 wⱼ]' were meant as [√−1(yⁱfⱼ − yⁿ⁻¹⁻ⁱf̃ⱼ)/2] the statement would be true; nothing in the text defines it so; the literal reading √−1·w_j fails.", "'ℝ·[√−1 wⱼ]' = √−1·ℝ·[w_j] (cf. Example 2.8): same failure."],
 prover_hint="refute", prover_note="In Fin μ → ℂ with star: w=(v+star v)/2, then star(I•w) = −I•w ≠ I•w whenever w≠0; take v=(1,i).", new_claim_suggested=None))

R.append(dict(claim_id="C38", outcome="COUNTEREXAMPLE", error_detected=True, confidence=0.85, severity="critical", category="Invalid inference",
 defect_location="Corollary 2.7, n odd, display l. 538-541", exact_quote=q38,
 evidence=common37 + "\n\nAdditionally the index range is inconsistent: $w_{j_m}$ is defined only for $j_m\\le\\lfloor(|I_m|+1)/2\\rfloor$ (l.536), but the sum runs over all $j\\in I_m$; read literally, the real dimension count is $2\\sum_{i<m}|I_i|+2|I_m|\\neq\\mu=2\\sum_{i<m}|I_i|+|I_m|$. Only with $j_m$ restricted to the first half does the count match $\\mu$. Also inherits C36's defect ($\\tilde f$ computed with $P$ instead of $P^{-1}$).",
 missing_hypothesis=None, stated_elsewhere=None,
 counterexample="Same as C37 for any weight i<m (or middle weight j≠α): √−1·w_j is conj-anti-fixed, so not a real class.",
 checks=["checks/C37_imaginary.py", "checks/C36_P_vs_Pinv.py"],
 passes=dict(restate="For n=2m+1: real primitive cohomology = Σ_j(ℝ[w_j]+ℝ[√−1w_j]) (|I_m| even) or that sum over j≠α plus ℝ[w_α] (|I_m| odd).",
  attack="√−1 w_j not real; index range over all I_m overcounts; α term real OK.",
  proof_steps="'immediate': ℝ[w_j] OK; ℝ[√−1 w_j] WRONG; range GAP", hypothesis_ledger="relies on C36, itself defective.",
  cross_statement="Depends on C36 (P vs P^{-1}) and repeats C37's error."),
 alternate_readings=["⌊|Iₘ| + 1/2⌋ as ⌊(|I_m|+1)/2⌋, j ranging over the first half of I_m: still fails for √−1 w_j."],
 prover_hint="refute", prover_note="Same witness as C37: star(I•w) = −I•w for real nonzero w.", new_claim_suggested=None))

R.append(dict(claim_id="C39", outcome="COUNTEREXAMPLE", error_detected=True, confidence=0.85, severity="critical", category="Invalid inference",
 defect_location="Example 2.8 (l. 546)", exact_quote=q39,
 evidence="Specialising C37 to n=2, e=3: $w=(1+\\mu\\,yD)/2$ with $\\mu=U_{1,\\gamma}/(24\\pi\\sqrt{-1})$ (C34, arithmetic correct) is a real class (granting Thm 2.3), so $\\mathbb R[w]+\\sqrt{-1}\\mathbb R[w]=\\mathbb C[w]$ is a complex line in $H^1(X,\\mathbb C)$, which is not $H^1(X,\\mathbb R)$ (real 2-dim, not $\\sqrt{-1}$-stable; it meets $\\mathbb C[w]$ only in $\\mathbb R[w]$). Correct: $\\mathbb R[(1+\\mu yD)/2]+\\mathbb R[\\sqrt{-1}(1-\\mu yD)/2]$. See `checks/C37_imaginary.py` (rank of [RHS | H_R] = 3 ≠ 2).",
 missing_hypothesis=None, stated_elsewhere=None,
 counterexample="Elliptic curve with periods ω1=1, ω2=τ: w real, √−1·w purely imaginary, so √−1ℝ[w] ⊄ H^1(X,ℝ).",
 checks=["checks/C37_imaginary.py"],
 passes=dict(restate="For the plane cubic: φ_C^{-1}P(H^1(X,ℝ)) = ℝ[(1+μyD)/2] + √−1ℝ[(1+μyD)/2].", attack="RHS is ℂ·w, a complex line.",
  proof_steps="specialisation of C37: OK; C37 itself WRONG", hypothesis_ledger="n=2,e=3; |I_0|=1 so C24 single-functional gap absent.",
  cross_statement="Consistent specialisation of C37/C34; inherits C37's error."),
 alternate_readings=["Intended √−1ℝ[(1−μyD)/2] would be correct; the literal text is not."],
 prover_hint="refute", prover_note="Same as C37 with g=1.", new_claim_suggested=None))

out = os.path.join(base, 'math-audit-v5-bal', 'audit', 'adversary_adv5.json')
json.dump({"reviews": R}, open(out, 'w', encoding='utf8'), ensure_ascii=False, indent=1)
print("wrote", out, len(R))
