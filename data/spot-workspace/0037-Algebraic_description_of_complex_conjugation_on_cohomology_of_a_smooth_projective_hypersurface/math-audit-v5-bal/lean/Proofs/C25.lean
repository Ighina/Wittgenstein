import Mathlib

/-!
Claim C25 — proof of Theorem 2.3, §2.3, paper line 472 (linear-algebra model).

Verbatim: "Then in view of Lemma 2.5, finding \(\phi_{\mathbb{C}}^{-1}(\phi_{\mathbb{C}}(U_k))\)
for \(U_k = y^i f_{j_i}(x)\) amounts to finding \(h_{j_i}(x)\) such that
\(R(y^i f_{j_i}, y^{n-1-i}h_{j_i}) = U_{k,\gamma}\)."
(The overline on the inner φ_C(U_k) is lost in OCR; the target is conj φ_C(U_k).)

Translation: the unknown is the class [y^{n−1−i} h] in the weight-(n−1−i) part of the Jacobian
quotient, modelled as W = Fin d → ℂ with d ≥ 1 its dimension (= |I_i|, unrestricted by the
paper); h ↦ R(y^i f, y^{n−1−i} h) is a nonzero linear functional ℓ on W. "Amounts to" requires
that the single condition ℓ h = c determine the class: for every value c there is exactly one
h with ℓ h = c.
Deviations from the paper: model of the quotient as a coordinate space of dimension d.
-/

namespace PaperAudit.C25

def claim : Prop :=
  ∀ (d : ℕ), 1 ≤ d → ∀ (ℓ : (Fin d → ℂ) →ₗ[ℂ] ℂ), ℓ ≠ 0 → ∀ (c : ℂ),
    ∃! h : Fin d → ℂ, ℓ h = c

end PaperAudit.C25

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C25.lean): DO NOT EDIT ====

namespace PaperAudit.C25

-- Helper lemmas may go here. Finish with EXACTLY ONE of:
--   theorem proved  : claim   := by ...
--   theorem refuted : ¬ claim := by ...
-- Optional extras, reported but never a substitute for the two above:
--   theorem nonvacuous : <the hypotheses of `claim` are jointly satisfiable> := ...
--   theorem repaired   : <claim with the missing hypothesis added>          := ...


theorem refuted : ¬ claim := by
  intro h
  obtain ⟨x, _, hu⟩ := h 2 (by norm_num) (LinearMap.proj 0) (by
    intro h0
    have := congrArg (fun f => f (Pi.single 0 1)) h0
    simp at this) 0
  have h1 := hu 0 (by simp)
  have h2 := hu (Pi.single 1 1) (by simp)
  have := congrFun (h1.trans h2.symm) 1
  simp at this

end PaperAudit.C25
