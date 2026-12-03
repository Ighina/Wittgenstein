import Mathlib

/-!
Claim C01 — Proposition 2.1, §2, paper lines 25–26.

Verbatim: "Let G be a topological group. If G is not abelian or it has an element of order
greater than 2, then G has a non-trivial topological automorphism."

Translation: topological automorphism = `G ≃ₜ* G` (group iso + homeomorphism, l. 1);
non-trivial = `≠ ContinuousMulEquiv.refl G`. "order greater than 2" includes infinite order,
rendered `orderOf x = 0 ∨ 2 < orderOf x` (Mathlib: `orderOf x = 0` iff infinite order).
Deviations from the paper: `G : Type` (universe 0).
-/

namespace PaperAudit.C01

def claim : Prop :=
  ∀ (G : Type) [Group G] [TopologicalSpace G] [IsTopologicalGroup G],
    ((∃ a b : G, a * b ≠ b * a) ∨ (∃ x : G, orderOf x = 0 ∨ 2 < orderOf x)) →
    ∃ φ : G ≃ₜ* G, φ ≠ ContinuousMulEquiv.refl G

end PaperAudit.C01

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C01.lean): DO NOT EDIT ====

namespace PaperAudit.C01

theorem proved : claim := by
  intro G _ _ _ h
  by_cases hc : ∃ a b : G, a * b ≠ b * a
  · obtain ⟨a, b, hab⟩ := hc
    refine ⟨{ toMulEquiv := MulAut.conj a, continuous_toFun := ?_, continuous_invFun := ?_ }, ?_⟩
    · change Continuous fun x : G => a * x * a⁻¹
      fun_prop
    · change Continuous fun x : G => (MulAut.conj a).symm x
      simp only [MulAut.conj_symm_apply]
      fun_prop
    · intro heq
      have := congrArg (fun f : G ≃ₜ* G => f b) heq
      simp [MulAut.conj_apply] at this
      apply hab
      have h3 : a * b = b * a := by
        rw [mul_inv_eq_iff_eq_mul] at this
        exact this
      exact h3
  · push Not at hc
    obtain ⟨x, hx⟩ : ∃ x : G, orderOf x = 0 ∨ 2 < orderOf x := by
      rcases h with h | h
      · obtain ⟨a, b, hab⟩ := h; exact absurd (hc a b) hab
      · exact h
    let e : G ≃* G :=
      { toFun := fun y => y⁻¹, invFun := fun y => y⁻¹, left_inv := inv_inv, right_inv := inv_inv,
        map_mul' := fun a b => by simp [mul_inv_rev, hc] }
    refine ⟨{ toMulEquiv := e, continuous_toFun := continuous_inv, continuous_invFun := continuous_inv }, ?_⟩
    intro heq
    have := congrArg (fun f : G ≃ₜ* G => f x) heq
    simp [e] at this
    have h2 : x * x = 1 := mul_eq_one_iff_eq_inv.mpr this.symm
    have hd : orderOf x ∣ 2 := orderOf_dvd_of_pow_eq_one (by simpa [pow_two] using h2)
    have hle := Nat.le_of_dvd (by norm_num) hd
    rcases hx with hx | hx
    · rw [hx] at hd; simp at hd
    · omega

end PaperAudit.C01
