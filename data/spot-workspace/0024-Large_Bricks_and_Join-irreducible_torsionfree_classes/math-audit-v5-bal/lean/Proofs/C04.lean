import Mathlib

/-!
Claim C04 — Remark 2.2, §2, paper line 31.

Verbatim: "We can see every monobrick as a poset with the following order relation Bi ≺ Bj if
there exists a monomorphism f: Bi → Bj. This relation is clearly reflexive and transitive.
Antisymmetry is a consequence of the definition of brick."

Translation: a brick (l. 11, "objects whose endomorphism ring is a skew-field") over a ring `R`
is a nonzero `R`-module `M` all of whose nonzero endomorphisms are bijective (equivalently
`Module.End R M` is a division ring). Antisymmetry of ≺ on isomorphism classes: if there are
monomorphisms (injective linear maps) `f : B₁ → B₂` and `g : B₂ → B₁` between bricks, then
`B₁ ≅ B₂`; we state the stronger-looking but equivalent-in-proof form "f itself is bijective".
Deviations from the paper: modules over an arbitrary ring `R` in `Type` (the paper's Λ is a
finite-dimensional algebra; the remark claims antisymmetry follows from the brick property
alone, without finite dimension). Conclusion: `Function.Bijective f`, which implies `B₁ ≅ B₂`.
-/

namespace PaperAudit.C04

/-- A brick: nonzero module whose nonzero endomorphisms are all invertible. -/
def IsBrick (R M : Type) [Ring R] [AddCommGroup M] [Module R M] : Prop :=
  Nontrivial M ∧ ∀ φ : M →ₗ[R] M, φ ≠ 0 → Function.Bijective φ

def claim : Prop :=
  ∀ (R : Type) [Ring R] (B₁ B₂ : Type) [AddCommGroup B₁] [Module R B₁]
    [AddCommGroup B₂] [Module R B₂],
    IsBrick R B₁ → IsBrick R B₂ →
    ∀ (f : B₁ →ₗ[R] B₂) (g : B₂ →ₗ[R] B₁),
      Function.Injective f → Function.Injective g → Function.Bijective f

end PaperAudit.C04

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C04.lean): DO NOT EDIT ====

namespace PaperAudit.C04

-- Helper lemmas may go here. Finish with EXACTLY ONE of:
--   theorem proved  : claim   := by ...
--   theorem refuted : ¬ claim := by ...
-- Optional extras, reported but never a substitute for the two above:
--   theorem nonvacuous : <the hypotheses of `claim` are jointly satisfiable> := ...
--   theorem repaired   : <claim with the missing hypothesis added>          := ...

theorem proved : claim := by
  intro R _ B₁ B₂ _ _ _ _ h1 h2 f g hf hg
  obtain ⟨hn, h1'⟩ := h1
  have hne : g.comp f ≠ 0 := by
    obtain ⟨x, y, hxy⟩ := hn
    intro h
    have : ∀ z, g (f z) = 0 := fun z => by simpa using LinearMap.congr_fun h z
    apply hxy
    apply hf; apply hg
    rw [this x, this y]
  have hb := h1' _ hne
  refine ⟨hf, fun y => ?_⟩
  obtain ⟨x, hx⟩ := hb.2 (g y)
  exact ⟨x, hg (by simpa using hx)⟩


end PaperAudit.C04
