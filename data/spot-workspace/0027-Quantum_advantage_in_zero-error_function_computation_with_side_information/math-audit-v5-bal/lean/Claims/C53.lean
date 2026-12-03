import Mathlib

/-!
Claim C53 — Proof of Theorem 5, App. D-A, paper lines 461-465 (proof step: the off-diagonal identity only; the Hermitian, diagonal and PSD assertions of l. 466-469 are claim C47).

Verbatim: "a_{ij} = 1 - ⟨u_i, u_j⟩ / (⟨c, u_i⟩⟨c, u_j⟩), i ≠ j ... -a_{ij} = (c - u_i/⟨c, u_i⟩)†(c - u_j/⟨c, u_j⟩)"

Translation: ⟨v,u⟩ := v†u (l. 152) is Mathlib's `inner ℂ v u` (conjugate-linear in the first
argument). u_i are the unit vectors of an orthogonal representation of G (non-adjacent distinct
vertices orthogonal, Definition 4) and c a unit handle with ⟨c,u_i⟩ ≠ 0 (needed for the
divisions). The claim is the displayed identity for every pair i ≠ j.
Deviations from the paper: the paper takes (c, u) optimal for ϑ_C(G); the identity is asserted as
an algebraic consequence of the definition of a_ij, so it is stated for every representation and
handle with ⟨c,u_i⟩ ≠ 0. (An optimal pair with this property exists in the counterexample regime
— e.g. complete graphs, where |⟨c,u_i⟩| = 1 is optimal.)
-/

namespace PaperAudit.C53

def claim : Prop :=
  ∀ (n d : ℕ) (G : SimpleGraph (Fin n)) (u : Fin n → EuclideanSpace ℂ (Fin d))
    (c : EuclideanSpace ℂ (Fin d)),
    (∀ i, ‖u i‖ = 1) → (∀ i j, i ≠ j → ¬ G.Adj i j → inner ℂ (u i) (u j) = 0) → ‖c‖ = 1 →
    (∀ i, inner ℂ c (u i) ≠ 0) →
    ∀ i j, i ≠ j →
      -(1 - inner ℂ (u i) (u j) / (inner ℂ c (u i) * inner ℂ c (u j))) =
        inner ℂ (c - (inner ℂ c (u i))⁻¹ • u i) (c - (inner ℂ c (u j))⁻¹ • u j)

end PaperAudit.C53
