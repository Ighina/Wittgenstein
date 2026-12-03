import Mathlib

/-!
Claim C44 — 4.3.5, period of the Shafarevich–Tate family, paper lines 459–464.

Verbatim: "the map Per_{ШТ} is an isomorphism onto the affine line {[σ + tη] | t ∈ ℂ} ⊂
ℙ(H²(X,ℂ)). In particular, the image of Per_{ШТ} lies in Ω_Λ." (Ω_Λ: q(σ) = 0 and
q(σ, σ̄) > 0, l. 447–448.)

Translation: V = H²(X,ℂ), q the ℂ-bilinear extension of the BBF form. σ, σbar = σ̄, η are
vectors; η is real so the conjugate of σ + tη is σbar + t̄·η. Claim: q(σ+tη, σ+tη) = 0 and
q(σ+tη, conj(σ+tη)) = q(σ, σ̄), so the two conditions of Ω_Λ are inherited from those of σ.
Deviations from the paper: q(σ,η) = 0 and q(η,σ̄) = 0 (η is of type (1,1)) and q(η) = 0
(η is pulled back from B) are made explicit; the paper uses them implicitly.
-/

namespace PaperAudit.C44

def claim : Prop :=
  ∀ (V : Type) [AddCommGroup V] [Module ℂ V] (q : LinearMap.BilinForm ℂ V), q.IsSymm →
    ∀ (σ σbar η : V), q σ σ = 0 → q η η = 0 → q σ η = 0 → q η σbar = 0 →
    ∀ t : ℂ, q (σ + t • η) (σ + t • η) = 0 ∧
      q (σ + t • η) (σbar + (starRingEnd ℂ t) • η) = q σ σbar

end PaperAudit.C44

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C44.lean): DO NOT EDIT ====

namespace PaperAudit.C44

theorem proved : claim := by
  intro V _ _ q hq σ σbar η h1 h2 h3 h4 t
  have h5 : q η σ = 0 := by rw [← hq.eq σ η]; exact h3
  constructor
  · simp [map_add, map_smul, h1, h2, h3, h5]
  · simp [map_add, map_smul, h2, h3, h4]

end PaperAudit.C44
