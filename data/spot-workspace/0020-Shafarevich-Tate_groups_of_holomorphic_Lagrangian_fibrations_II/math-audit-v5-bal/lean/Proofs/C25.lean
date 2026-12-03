import Mathlib

/-!
Claim C25 — Corollary 2.2.8, proof step, §2.2.5, paper line 292.

Verbatim: "The subgroup of torsion elements of this group is p(H²(X,ℚ))/p(H²(X,ℤ))."
("this group" = H^{0,2}(X)/p(H²(X,ℤ)), H^{0,2}(X) ≅ ℂ.)

Translation: Λ = p(H²(X,ℤ)) is an additive subgroup of ℂ ≅ H^{0,2}(X); p(H²(X,ℚ)) is the
ℚ-span of Λ (p is linear). The class of x is torsion in ℂ/Λ iff m·x ∈ Λ for some m > 0.
Claim: x + Λ is torsion ⇔ x ∈ span_ℚ Λ.
Deviations from the paper: none.
-/

namespace PaperAudit.C25

def claim : Prop :=
  ∀ (Λ : AddSubgroup ℂ) (x : ℂ),
    (∃ m : ℕ, 0 < m ∧ (m : ℂ) * x ∈ Λ) ↔ x ∈ Submodule.span ℚ (Λ : Set ℂ)

end PaperAudit.C25

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C25.lean): DO NOT EDIT ====

namespace PaperAudit.C25

theorem proved : claim := by
  intro Λ x
  constructor
  · rintro ⟨m, hm, h⟩
    have hx : x = ((1 : ℚ) / m) • ((m : ℂ) * x) := by
      have : (m : ℂ) ≠ 0 := by exact_mod_cast hm.ne'
      rw [Rat.smul_def]; push_cast; field_simp
    rw [hx]
    exact Submodule.smul_mem _ _ (Submodule.subset_span h)
  · intro hx
    induction hx using Submodule.span_induction with
    | mem y hy => exact ⟨1, one_pos, by simpa using hy⟩
    | zero => exact ⟨1, one_pos, by simp⟩
    | add y z _ _ ihy ihz =>
      obtain ⟨m, hm, h1⟩ := ihy
      obtain ⟨n, hn, h2⟩ := ihz
      refine ⟨m * n, Nat.mul_pos hm hn, ?_⟩
      have e : ((m * n : ℕ) : ℂ) * (y + z) = (n : ℕ) • ((m : ℂ) * y) + (m : ℕ) • ((n : ℂ) * z) := by
        simp only [nsmul_eq_mul]; push_cast; ring
      rw [e]
      exact Λ.add_mem (Λ.nsmul_mem h1 _) (Λ.nsmul_mem h2 _)
    | smul c y _ ihy =>
      obtain ⟨m, hm, h1⟩ := ihy
      refine ⟨m * c.den, Nat.mul_pos hm c.den_pos, ?_⟩
      have hd : (c.den : ℂ) ≠ 0 := by exact_mod_cast c.den_nz
      have e : ((m * c.den : ℕ) : ℂ) * (c • y) = (c.num) • ((m : ℂ) * y) := by
        rw [Rat.smul_def, Rat.cast_def c, zsmul_eq_mul]; push_cast; field_simp
      rw [e]
      exact Λ.zsmul_mem h1 _

end PaperAudit.C25
