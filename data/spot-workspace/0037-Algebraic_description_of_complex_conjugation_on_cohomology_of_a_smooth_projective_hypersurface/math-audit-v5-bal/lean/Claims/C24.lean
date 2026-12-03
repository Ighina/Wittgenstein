import Mathlib

/-!
Claim C24 — Theorem 2.3, §2.2, paper lines 250–339 (necessary consequence, linear-algebra model).

Verbatim: "Let us choose any polynomial \( y^{n-1-i} g_{j_i}(x) \in A_{cX} \) such that
\( f_{j_i}(x) \cdot g_{j_i}(x) \) does not belong to the Jacobian ideal \( \mathrm{Jac}(G) \). If we
define ... \tilde{f}_{j_i}(x) := \frac{b_{i, n-1-i}\ U_{k,\gamma}}{r_{f_{j_i}, g_{j_i}}\,
(2\pi\sqrt{-1})^{n-1} e(e-1)^n} \cdot g_{j_i}(x) ... then we have
\overline{\varphi_\mathbb{C}([y^i f_{j_i}(x)])} = \varphi_\mathbb{C}([y^{n-1-i} \tilde{f}_{j_i}(x)])"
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
|I_0| = h^{1,0} = 3).
-/

namespace PaperAudit.C24

def claim : Prop :=
  ∀ (d : ℕ), 1 ≤ d → ∀ (ℓ : (Fin d → ℂ) →ₗ[ℂ] ℂ), ℓ ≠ 0 → ∀ (c : ℂ), c ≠ 0 →
    ∃ v₀ : Fin d → ℂ, ∀ g : Fin d → ℂ, ℓ g ≠ 0 → (c / ℓ g) • g = v₀

end PaperAudit.C24
