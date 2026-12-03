import Mathlib

/-!
Claim C05 — Lemma 1 (continuity of the trivial extension), paper lines 84–86.

Verbatim: "To see that \( \tilde{\varphi} \) is continuous, note that \( H \), being an open
subgroup, is also closed, ..."

Translation: G a topological additive commutative group (LCA, Hausdorff as in the paper),
H an open additive subgroup, φ : H → ℝ continuous (subspace topology). The trivial
extension (l. 74–82) is `fun g => if h : g ∈ H then φ ⟨g, h⟩ else 0`.
Deviations from the paper: none.
-/

namespace PaperAudit.C05

open Classical in
/-- Trivial extension, paper l. 74–82. -/
noncomputable def trivExt {G : Type} [AddCommGroup G] (H : AddSubgroup G) (φ : H → ℝ) :
    G → ℝ :=
  fun g => if h : g ∈ H then φ ⟨g, h⟩ else 0

def claim : Prop :=
  ∀ (G : Type) [AddCommGroup G] [TopologicalSpace G] [IsTopologicalAddGroup G]
    [LocallyCompactSpace G] [T2Space G] (H : AddSubgroup G),
    IsOpen (H : Set G) → ∀ φ : H → ℝ, Continuous φ → Continuous (trivExt H φ)

end PaperAudit.C05

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C05.lean): DO NOT EDIT ====

namespace PaperAudit.C05

theorem proved : claim := by
  intro G _ _ _ _ _ H hH φ hφ
  have hC : IsClosed (H : Set G) := AddSubgroup.isClosed_of_isOpen H hH
  rw [continuous_iff_continuousAt]
  intro g
  by_cases hg : g ∈ H
  · have he := hH.isOpenEmbedding_subtypeVal
    have h1 : ContinuousAt (trivExt H φ ∘ ((↑) : H → G)) ⟨g, hg⟩ := by
      have : (trivExt H φ ∘ ((↑) : H → G)) = φ := by
        funext x
        simp [trivExt, x.2]
      rw [this]; exact hφ.continuousAt
    exact he.continuousAt_iff.mp h1
  · have : (trivExt H φ) =ᶠ[nhds g] fun _ => (0:ℝ) := by
      filter_upwards [hC.isOpen_compl.mem_nhds hg] with x hx
      simp [trivExt, show x ∉ H from hx]
    exact (continuousAt_const).congr this.symm

end PaperAudit.C05
