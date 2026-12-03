import Mathlib

/-!
Claim C15 — Lemma 3.1, second part, §3.2, paper line 298 (proof l. 307–319).

Verbatim: "Moreover, \(q_\eta^{-1}(T', W') = \varnothing\) or \(q_\eta^{-1}(T', W')\) is isomorphic
to an affine space."

Translation: by Lemma 3.1 (3.7) and the identification p^{-1}(T',W') = Hom_I(T', W/W'),
q_η^{-1}(T',W') is the set of z in the vector space H = Hom_I(T', W/W') with
x_{2,h} z − z x_{1,h} + u_h|_{T'} = 0 in Hom(T', W/W') for every arrow h. Collecting all arrows,
this is {z ∈ H | L z + u ∈ W'} for a K-linear map L : H → U, a vector u ∈ U and a subspace
W' ≤ U (U = ∏_h Hom(T', W), W' the maps landing in W'). "Isomorphic to an affine space" is
rendered as: a translate z₀ + N of a linear subspace N (here N = ker(π ∘ L), the solution set of
the homogeneous equation, π : U → U/W').
Deviations from the paper: the specific L, u, W' are abstracted to arbitrary ones (the claim is
the general linear-algebra fact the paper uses).
-/

namespace PaperAudit.C15

def claim : Prop :=
  ∀ (K : Type) [Field K] (H U : Type) [AddCommGroup H] [Module K H]
    [AddCommGroup U] [Module K U]
    (L : H →ₗ[K] U) (u : U) (W' : Submodule K U),
    {z : H | L z + u ∈ W'} = ∅ ∨
      ∃ z₀ : H, {z : H | L z + u ∈ W'} =
        {z : H | ∃ y ∈ LinearMap.ker (W'.mkQ ∘ₗ L), z = z₀ + y}

end PaperAudit.C15

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C15.lean): DO NOT EDIT ====

namespace PaperAudit.C15

theorem proved : claim := by
  intro K _ H U _ _ _ _ L u W'
  by_cases hne : {z : H | L z + u ∈ W'}.Nonempty
  · right
    obtain ⟨z₀, hz₀⟩ := hne
    refine ⟨z₀, ?_⟩
    ext z
    simp only [Set.mem_setOf_eq, LinearMap.mem_ker, LinearMap.coe_comp, Function.comp_apply,
      Submodule.mkQ_apply, Submodule.Quotient.mk_eq_zero] at hz₀ ⊢
    constructor
    · intro hz
      refine ⟨z - z₀, ?_, by abel⟩
      have := W'.sub_mem hz hz₀
      simpa [map_sub, add_sub_add_right_eq_sub] using this
    · rintro ⟨y, hy, rfl⟩
      have := W'.add_mem hy hz₀
      have e : L y + (L z₀ + u) = L z₀ + (L y + u) := by abel
      rw [e] at this
      simpa [map_add, add_assoc] using this
  · left
    exact Set.not_nonempty_iff_eq_empty.mp hne

end PaperAudit.C15
