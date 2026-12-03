"""Writes the frozen-candidate Lean statement files Claims/<ID>.lean (one claim each)."""
import os, sys

LEAN_DIR = r"C:\Users\Iacopo\Documents\Github\Wittgenstein\MATH_VERIFICATION\Paper\Paper\Audit\P0037OrchestrateMathV5Bal\Claims"

BSIGN = '''/-- The paper's sign `b_{i,j} = (-1)^{i(i+1)/2 + j(j+1)/2 + j^2}` (2.11). `i*(i+1)` is even, so
the natural-number division is exact. -/
def bsign (i j : ℕ) : ℤ := (-1) ^ (i * (i + 1) / 2 + j * (j + 1) / 2 + j ^ 2)
'''

FILES = {}

FILES["C08"] = ('''Claim C08 — Footnote 1 (degree inequality behind it), §2.1, paper line 160.

Verbatim: "If $r \\geq n$, then the $wt\\ r$ homogeneous part belongs to the Jacobian ideal, i.e.,
$A_{c_X,(r)} \\subset Jac(S) \\cap A_{c_X,(r)}$."

Translation: an element y^r f of A_{c_X} has deg f = c_X + r e = e(r+1) − (n+1) (l. 192 logic).
The footnote rests on this degree exceeding the socle degree (n+1)(e−2) of k[x]/Jac(G) (l. 270).
The claim is the arithmetic inequality, over ℤ (no truncated subtraction).
Deviations from the paper: `1 ≤ e` (e is a degree; e > 1 is assumed at l. 178), `1 ≤ n`
(X ⊂ P^n has dimension n − 1 ≥ 0). This is a PROOF_STEP supporting the footnote, not the
footnote's ideal-membership statement itself.''', '',
'''def claim : Prop :=
  ∀ (e n r : ℤ), 1 ≤ e → 1 ≤ n → n ≤ r → (n + 1) * (e - 2) < e * (r + 1) - (n + 1)''')

FILES["C13"] = ('''Claim C13 — §2.2, paper line 178.

Verbatim: "Henceforth, we assume \\(e > 1\\) and accordingly \\(\\mu > 0\\)."

Translation: μ is the explicit expression of l. 175,
μ = ((e−1)/e)((e−1)^n + (−1)^{n+1}), computed in ℚ (e > 1 so e ≠ 0, no division convention
issue). The claim: for every n ≥ 1 and e > 1 this is positive.
Deviations from the paper: `1 ≤ n` (X ⊂ P^n is a hypersurface of dimension n − 1 ≥ 0); the
paper places no other restriction on n in this sentence.''', '',
'''/-- μ from l. 175. -/
def mu (n e : ℕ) : ℚ := ((e : ℚ) - 1) / e * (((e : ℚ) - 1) ^ n + (-1) ^ (n + 1))

def claim : Prop :=
  ∀ (n e : ℕ), 1 ≤ n → 1 < e → 0 < mu n e''')

FILES["C14"] = ('''Claim C14 — §2.2, paper line 180.

Verbatim: "In this case, the intersection pairing ... is skew-symmetric and non-degenerate.
Thus \\(\\mu\\) is an even number \\(2g\\) for some positive integer \\(g\\)."

Translation: n = 2m+2 (m ≥ 0, l. 180), e > 1 (l. 178); μ is the explicit expression of l. 175
in ℚ. Claim: μ = 2g for some natural g with 0 < g.
Deviations from the paper: none (μ is taken from the paper's formula l. 175 rather than as a
Betti number; C12 records that formula separately).''', '',
'''/-- μ from l. 175. -/
def mu (n e : ℕ) : ℚ := ((e : ℚ) - 1) / e * (((e : ℚ) - 1) ^ n + (-1) ^ (n + 1))

def claim : Prop :=
  ∀ (m e : ℕ), 1 < e → ∃ g : ℕ, 0 < g ∧ mu (2 * m + 2) e = 2 * g''')

FILES["C15"] = ('''Claim C15 — §2.2, paper line 189.

Verbatim: "given \\(I = I_0 \\sqcup \\cdots \\sqcup I_{2m+1}\\), Hodge symmetry implies that the
cardinality of \\(I_0 \\sqcup \\cdots \\sqcup I_m\\) is \\(g\\)."

Translation: `h q = |I_q|` for q = 0..2m+1 (0-based `Finset.range (2m+2)`); Hodge symmetry
h^{p,q} = h^{q,p} with p + q = 2m+1 reads `h q = h (2m+1−q)` for q ≤ 2m+1 (no truncation issue
there); |I| = μ = 2g (l. 168, 180). Claim: ∑_{q ≤ m} h q = g.
Deviations from the paper: none.''', '',
'''def claim : Prop :=
  ∀ (m g : ℕ) (h : ℕ → ℕ),
    (∀ q, q ≤ 2 * m + 1 → h q = h (2 * m + 1 - q)) →
    ∑ q ∈ Finset.range (2 * m + 2), h q = 2 * g →
    ∑ q ∈ Finset.range (m + 1), h q = g''')

FILES["C16"] = ('''Claim C16 — §2.2, paper lines 189–193.

Verbatim: "Then by (2.5) we can choose \(g\) elements of the form \(y^i f_{j_i}(x) \in A_c^X\) ...
Note that one has to have \deg f_{j_i} = c_X + i e = e - (n+1) + i e = e(i+1) - (n+1)"

Translation: over ℤ, d = deg f. Membership y^i f ∈ A_{c_X} means ch(y^i f) = −i e + d = c_X
(ch y = −e, ch x_k = 1, l. 76), with c_X = e − (n+1) (l. 84). Claim: then d = c_X + i e,
written out as d = e − (n+1) + i e, and e − (n+1) + i e = e(i+1) − (n+1).
Version 2: revised after the statement audit (v1 omitted the charge premise).
Deviations from the paper: none.''', '',
'''def claim : Prop :=
  ∀ (e n i d : ℤ), d - i * e = e - (n + 1) →
    d = e - (n + 1) + i * e ∧ e - (n + 1) + i * e = e * (i + 1) - (n + 1)''')

FILES["C17"] = ('''Claim C17 — Definition 2.2, §2.2, paper lines 219–231.

Verbatim: "U_{k,\\gamma} = \\sum_{i,j=1,\\cdots,2g} \\int_{\\gamma_i} \\phi_{\\mathbb{C}}(U_k) \\cdot
(\\gamma_i \\cdot \\gamma_j) \\cdot \\overline{\\int_{\\gamma_j} \\phi_{\\mathbb{C}}(U_k)} ... be the
\\(k\\)-th diagonal entry of the following \\(g \\times g\\) matrix P_X \\cdot Q \\cdot \\overline{P_X}^T"

Translation: P = P_X a g × 2g complex matrix with P k i = ∫_{γ_i} φ_C(U_k); Q the 2g × 2g
intersection matrix (taken arbitrary complex — the identity is purely algebraic); the
conjugate transpose \\overline{P_X}^T is `Pᴴ` (`Matrix.conjTranspose`, entrywise `star`).
Indices 0-based (`Fin`).
Deviations from the paper: Q is not restricted to the standard symplectic matrix (a
generalisation; the paper's Q is a special case).''', '',
'''def claim : Prop :=
  ∀ (g : ℕ) (P : Matrix (Fin g) (Fin (2 * g)) ℂ) (Q : Matrix (Fin (2 * g)) (Fin (2 * g)) ℂ)
    (k : Fin g),
    ∑ i, ∑ j, P k i * Q i j * star (P k j) = (P * Q * P.conjTranspose) k k''')

FILES["C21"] = ('''Claim C21 — Theorem 2.3, §2.2, paper line 250.

Verbatim: "Let us choose any polynomial \\( y^{n-1-i} g_{j_i}(x) \\in A_{cX} \\) such that
\\( f_{j_i}(x) \\cdot g_{j_i}(x) \\) does not belong to the Jacobian ideal ... a homogeneous
polynomial \\( \\tilde{f}_{j_i}(x) \\) ... of degree \\( e(n-i)-(n+1) \\)"

Translation: over ℤ. Membership y^{n−1−i} g ∈ A_{c_X} means ch = deg g − (n−1−i)e = c_X =
e − (n+1) (l. 76, 84). Claim: then deg g = e(n−i) − (n+1) (the degree given for f̃, a scalar
multiple of g), and deg f + deg g = (n+1)(e−2) when deg f = e(i+1) − (n+1) (l. 192), so f·g has
the degree on which r_h of (2.9) is defined (l. 270).
Deviations from the paper: none.''', '',
'''def claim : Prop :=
  ∀ (e n i d : ℤ), d - (n - 1 - i) * e = e - (n + 1) →
    d = e * (n - i) - (n + 1) ∧ (e * (i + 1) - (n + 1)) + d = (n + 1) * (e - 2)''')

FILES["C22"] = ('''Claim C22 — proof of Theorem 2.3, §2.3, paper line 472 (with (2.10), l. 304–306).

Verbatim: "Now it is clear that \\(h_{j_i} = \\tilde{f}_{j_i}\\) as defined in (2.10) satisfies the
desired condition."  The condition is R(y^i f, y^{n−1−i} h) = U_{k,γ} with
R([y^i f],[y^j g]) = b_{i,j}(2π√−1)^{n−1} e(e−1)^n r_{f g} for i + j = n − 1 (l. 279–283).

Translation: j = n − 1 − i; K = (2π√−1)^{n−1} e (e−1)^n; r = r_{f,g} ≠ 0 (l. 335);
f̃ = (b U/(r K)) · g (2.10), so by linearity of h ↦ r_h, r_{f f̃} = (b U/(r K)) · r.
Claim: b · K · r_{f f̃} = U.
Deviations from the paper: `1 < e` (l. 178), `1 ≤ n`, `i ≤ n − 1`; linearity of h ↦ r_h
(immediate from (2.9)) is used to write r_{f f̃} as a product.''', BSIGN,
'''def claim : Prop :=
  ∀ (n i e : ℕ), 1 ≤ n → i ≤ n - 1 → 1 < e → ∀ (U r : ℂ), r ≠ 0 →
    let K : ℂ := (2 * Real.pi * Complex.I) ^ (n - 1) * e * ((e : ℂ) - 1) ^ n
    let b : ℂ := (bsign i (n - 1 - i) : ℂ)
    b * K * ((b * U / (r * K)) * r) = U''')

FILES["C23"] = ('''Claim C23 — §2.2, paper line 246.

Verbatim: "Note that the same formula would realize the \\"complex conjugation\\" of
\\( y^{n-1-i} \\tilde{f}_{j_i} \\) to be \\( y^i f_{j_i} \\) as it should be; the asymmetry in
\\( b_{i,j} \\) cancels out the skew-symmetricity of \\( Q \\)."

Translation: n = 2m+2 (the setting of Theorem 2.3), i + j = n − 1 = 2m+1. The asymmetry of b
that cancels the skew-symmetry of Q is b_{j,i} = −b_{i,j}.
Deviations from the paper: the sentence is informal; its mathematical content is taken to be the
antisymmetry b_{j,i} = −b_{i,j} for i + j = n − 1, n even.''', BSIGN,
'''def claim : Prop :=
  ∀ (m i j : ℕ), i + j = 2 * m + 1 → bsign j i = - bsign i j''')

FILES["C24"] = ('''Claim C24 — Theorem 2.3, §2.2, paper lines 250–339 (necessary consequence, linear-algebra model).

Verbatim: "Let us choose any polynomial \\( y^{n-1-i} g_{j_i}(x) \\in A_{cX} \\) such that
\\( f_{j_i}(x) \\cdot g_{j_i}(x) \\) does not belong to the Jacobian ideal \\( \\mathrm{Jac}(G) \\). If we
define ... \\tilde{f}_{j_i}(x) := \\frac{b_{i, n-1-i}\\ U_{k,\\gamma}}{r_{f_{j_i}, g_{j_i}}\\,
(2\\pi\\sqrt{-1})^{n-1} e(e-1)^n} \\cdot g_{j_i}(x) ... then we have
\\overline{\\varphi_\\mathbb{C}([y^i f_{j_i}(x)])} = \\varphi_\\mathbb{C}([y^{n-1-i} \\tilde{f}_{j_i}(x)])"
(the overline is lost in the OCR of l. 312; it is restored from l. 266 and l. 464.)

Translation: Theorem 2.3 asserts the equality for ANY admissible g. Since φ_C is injective
(Theorem 2.1), it implies that the class [y^{n−1−i} f̃] in the weight-(n−1−i) part of the
Jacobian quotient does not depend on g. Model that part as W = Fin d → ℂ, d ≥ 1 its dimension
(= dim H_0^{i,n−1−i} = |I_i|, not restricted by the paper); the map h ↦ r_{f h} is a linear
functional ℓ on W, nonzero because f ∉ Jac and the pairing is perfect (an admissible g exists by
hypothesis); g admissible ⇔ ℓ g ≠ 0; c = b_{i,n−1−i} U_{k,γ}/((2π√−1)^{n−1} e(e−1)^n) ≠ 0
(U_{k,γ} = ∫ φ ∧ φ̄ ≠ 0 by Hodge–Riemann). Then [y^{n−1−i} f̃] = (c / ℓ g) • g.
Claim: there is one vector v₀ with (c / ℓ g) • g = v₀ for every g with ℓ g ≠ 0.
Deviations from the paper: this is a necessary consequence of Theorem 2.3, not the theorem
(Griffiths residues are not in Mathlib); the dimension d ranges over all d ≥ 1 since the paper's
Theorem 2.3 applies to every smooth hypersurface with n even (e.g. plane quartics have
|I_0| = h^{1,0} = 3).''', '',
'''def claim : Prop :=
  ∀ (d : ℕ), 1 ≤ d → ∀ (ℓ : (Fin d → ℂ) →ₗ[ℂ] ℂ), ℓ ≠ 0 → ∀ (c : ℂ), c ≠ 0 →
    ∃ v₀ : Fin d → ℂ, ∀ g : Fin d → ℂ, ℓ g ≠ 0 → (c / ℓ g) • g = v₀''')

FILES["C25"] = ('''Claim C25 — proof of Theorem 2.3, §2.3, paper line 472 (linear-algebra model).

Verbatim: "Then in view of Lemma 2.5, finding \\(\\phi_{\\mathbb{C}}^{-1}(\\phi_{\\mathbb{C}}(U_k))\\)
for \\(U_k = y^i f_{j_i}(x)\\) amounts to finding \\(h_{j_i}(x)\\) such that
\\(R(y^i f_{j_i}, y^{n-1-i}h_{j_i}) = U_{k,\\gamma}\\)."
(The overline on the inner φ_C(U_k) is lost in OCR; the target is conj φ_C(U_k).)

Translation: the unknown is the class [y^{n−1−i} h] in the weight-(n−1−i) part of the Jacobian
quotient, modelled as W = Fin d → ℂ with d ≥ 1 its dimension (= |I_i|, unrestricted by the
paper); h ↦ R(y^i f, y^{n−1−i} h) is a nonzero linear functional ℓ on W. "Amounts to" requires
that the single condition ℓ h = c determine the class: for every value c there is exactly one
h with ℓ h = c.
Deviations from the paper: model of the quotient as a coordinate space of dimension d.''', '',
'''def claim : Prop :=
  ∀ (d : ℕ), 1 ≤ d → ∀ (ℓ : (Fin d → ℂ) →ₗ[ℂ] ℂ), ℓ ≠ 0 → ∀ (c : ℂ),
    ∃! h : Fin d → ℂ, ℓ h = c''')

FILES["C29"] = ('''Claim C29 — (2.16), §2.3, paper lines 357–359, from l. 377–392.

Verbatim: "\\int_{\\mathbb{P}^n} \\left[\\frac{h(x)\\Omega_x}{\\frac{\\partial G}{\\partial x_0} ...}\\right]
= (2\\pi \\sqrt{-1})^n (e-1)^n r_{h(x)}", derived from
"... = \\frac{(2\\pi\\sqrt{-1})^n}{e-1}\\operatorname{Res}_0 \\{...\\}" (l. 392) and
"\\operatorname{Res}_0 \\{...\\} = (e-1)^{n+1} r_h" (l. 378).

Translation: `I` is the integral, `Res` the Grothendieck residue, `r` = r_h, all complex numbers;
the two cited formulas are hypotheses (they are results of [6]); the claim is that they give (2.16).
Deviations from the paper: `1 < e` (standing assumption l. 178) so that e − 1 ≠ 0.''', '',
'''def claim : Prop :=
  ∀ (n e : ℕ) (I Res r : ℂ), 1 < e →
    I = (2 * Real.pi * Complex.I) ^ n / ((e : ℂ) - 1) * Res →
    Res = ((e : ℂ) - 1) ^ (n + 1) * r →
    I = (2 * Real.pi * Complex.I) ^ n * ((e : ℂ) - 1) ^ n * r''')

FILES["C31"] = ('''Claim C31 — step (2.14)→(2.15) in the proof of Lemma 2.5, §2.3, paper lines 426–433.

Verbatim: "c_{i, j} \\frac{(-1)^{i+j} i! j! f(x)g(x)\\Omega_x}{...} \\tag{2.15} =
\\frac{b_{i, j} \\cdot e}{2\\pi\\sqrt{-1}} \\int ..." with
c_{i,j} = \\frac{(-1)^{\\frac{i(i+1)}{2} + \\frac{j(j+1)}{2} + n-1 + j^2}}{i!j!} e (l. 388) and
b_{i,j} = (-1)^{\\frac{i(i+1)}{2} + \\frac{j(j+1)}{2} + j^2} (l. 326).

Translation: the scalar identity c_{i,j} · (−1)^{i+j} i! j! = b_{i,j} · e in ℚ, for naturals
with i + j = n − 1 (l. 349). (The common factor 1/(2π√−1) ∫ f g Ω/∏G_k is the same on both
sides.)
Deviations from the paper: `1 ≤ n` so that n − 1 is not truncated.''', BSIGN,
'''def claim : Prop :=
  ∀ (n i j e : ℕ), 1 ≤ n → i + j = n - 1 →
    let c : ℚ := (-1) ^ (i * (i + 1) / 2 + j * (j + 1) / 2 + (n - 1) + j ^ 2) * e /
      ((i.factorial : ℚ) * j.factorial)
    c * (-1) ^ (i + j) * i.factorial * j.factorial = (bsign i j : ℚ) * e''')

FILES["C32"] = ('''Claim C32 — step (2.15)→(2.16) in the proof of Lemma 2.5, §2.3, paper lines 432–439.

Verbatim: "= \\frac{b_{i, j} \\cdot e}{2\\pi\\sqrt{-1}} \\int_{\\mathbb{P}^n} \\frac{f(x)g(x)\\Omega_x}{...}
\\tag{2.16} = b_{i, j}(2\\pi\\sqrt{-1})^{n-1} e(e-1)^n r_{f(x)g(x)}."

Translation: by (2.16) the integral equals (2π√−1)^n (e−1)^n r (r = r_{fg}); the claim is
(b e / (2π√−1)) · (2π√−1)^n (e−1)^n r = b (2π√−1)^{n−1} e (e−1)^n r in ℂ.
Deviations from the paper: `1 ≤ n` (so the exponent n − 1 is a genuine natural).''', '',
'''def claim : Prop :=
  ∀ (n : ℕ) (b e r : ℂ), 1 ≤ n →
    b * e / (2 * Real.pi * Complex.I) * ((2 * Real.pi * Complex.I) ^ n * (e - 1) ^ n * r) =
      b * (2 * Real.pi * Complex.I) ^ (n - 1) * e * (e - 1) ^ n * r''')

FILES["C34"] = ('''Claim C34 — Example 2.4, §2.2, paper lines 260–261.

Verbatim: "\mu := \frac{\int_{\gamma_1} \omega \cdot \int_{\gamma_2} \omega - \int_{\gamma_2} \omega
\cdot \int_{\gamma_1} \omega}{24\pi\sqrt{-1}} \in \mathbb{C}, \quad \omega = \varphi_{\mathbb{C}}([1])."
(the overlines on the second factors are lost in OCR; restored from Definition 2.2, l. 222.)

Translation: Example 2.4 specialises (2.10) to n = 2, e = 3, i = 0 (U_1 = [1], f = 1), g = D,
r_{1·D} = r_D = 1 (l. 242), so the coefficient of D in f̃ is
b_{0,1} U_{1,γ} / (r (2π√−1)^{n−1} e (e−1)^n). Numerator: with periods P i = ∫_{γ_i} ω (0-based)
and Q = !![0,1;−1,0] (l. 183 with g = 1), U_{1,γ} = Σ_{i,j} P i Q i j conj(P j) (Definition 2.2)
equals P 0 conj(P 1) − P 1 conj(P 0), the numerator of l. 261, and b_{0,1} = 1. Denominator:
r (2π√−1)^{n−1} e (e−1)^n = 24π√−1. Claim: the conjunction of these three facts, i.e. the
coefficient is exactly the paper's μ.
Version 2: revised after the statement audit (v1 checked only the denominator).
Deviations from the paper: none.''', BSIGN,
'''def claim : Prop :=
  bsign 0 1 = 1 ∧
    (∀ P : Fin 2 → ℂ,
      ∑ i, ∑ j, P i * (!![0, 1; -1, 0] : Matrix (Fin 2) (Fin 2) ℂ) i j * star (P j) =
        P 0 * star (P 1) - P 1 * star (P 0)) ∧
    ((1 : ℂ) * (2 * Real.pi * Complex.I) ^ (2 - 1) * (3 : ℂ) * ((3 : ℂ) - 1) ^ 2 =
      24 * Real.pi * Complex.I)''')

FILES["C37"] = ('''Claim C37 — Corollary 2.7 (n even), §2.5, paper lines 521–530 (coordinate model).

Verbatim: "wⱼᵢ = (yⁱfⱼᵢ + yⁿ⁻¹⁻ⁱf̃ⱼᵢ) / 2 ... Then we have
(φC⁻¹ ◦ P)(Hⁿ⁻¹_{prim}(X, ℝ)) = ∑_{j ∈ I₀ ⊔···⊔ I_{(n−2)/2}} ( ℝ·[wⱼ] + ℝ·[√−1 wⱼ] )"

Translation: μ = 2g. Identify H_0 with ℂ^{2g} (`Fin (2*g) → ℂ`) through a basis of
H^{n−1}_prim(X,ℝ); then complex conjugation 1 ⊗ c is componentwise `star` and
P(H^{n−1}_prim(X,ℝ)) is the real subspace {x | star x = x}. Apply the ℂ-linear isomorphism φ_C to
both sides: with v j = φ_C([U_j]) for the g basis elements U_j of (2.6) (all weights i ≤ m),
Theorem 2.3 gives φ_C([y^{n−1−i} f̃_j]) = star (v j), so φ_C([w_j]) = (v j + star (v j))/2 and
φ_C([√−1 w_j]) = √−1 · φ_C([w_j]). The vectors v j together with star (v j) form a basis of H_0
(the U_j are a basis of ⊕_{i≤m} H_0^{n−1−i,i}, their conjugates of the complementary half);
this is the hypothesis `LinearIndependent`. Claim: the ℝ-span of all w j and √−1 • w j equals the
set of star-fixed vectors.
Version 2: revised after the statement audit (v1 asserted only that √−1·w_j is real).
Deviations from the paper: coordinate model of H_0; the theorem-2.3 identification of the
conjugate is built into the definition of w.''', '',
'''def claim : Prop :=
  ∀ (g : ℕ) (v : Fin g → (Fin (2 * g) → ℂ)),
    LinearIndependent ℂ (Sum.elim v (fun j => star (v j))) →
    let w : Fin g → (Fin (2 * g) → ℂ) := fun j => (1 / 2 : ℂ) • (v j + star (v j))
    ((Submodule.span ℝ (Set.range w ∪ Set.range (fun j => Complex.I • w j)) :
        Submodule ℝ (Fin (2 * g) → ℂ)) : Set (Fin (2 * g) → ℂ)) = {x | star x = x}''')


def render(cid, header, extra, body):
    return ("import Mathlib\n\n/-!\n" + header + "\n-/\n\nnamespace PaperAudit." + cid + "\n\n"
            + (extra + "\n" if extra else "") + body + "\n\nend PaperAudit." + cid + "\n")


if __name__ == "__main__":
    only = sys.argv[1:]
    for cid, (h, extra, body) in FILES.items():
        if only and cid not in only:
            continue
        with open(os.path.join(LEAN_DIR, cid + ".lean"), "w", encoding="utf-8", newline="\n") as fh:
            fh.write(render(cid, h, extra, body))
        print("wrote", cid)
