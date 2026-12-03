import Mathlib

/-!
Claim C87 — equation (4.5), §4.3, paper lines 1167–1169.

Verbatim: "k_∞ ↔ ⟨γ x^{a−c}, xy^{−1}z, xy⟩ = ⟨J(γ)γ, xy^{−1}z, xy⟩."

Encoding: Gal(k~/k) = <γ, x, y, z> is a free Z_p-module written multiplicatively in the paper;
here it is `Fin 4 → ℤ_[p]` with basis order (γ, x, y, z), so `γ x^a y^b z^c` is `![1, a, b, c]`.
J(γ) = γ x^{a−b−c} y^{a+b−c} z^{a+b+c} (Lemma 4.1.4, D̄₁; l. 1130), so J(γ)γ = γ² x^{a−b−c} y^{a+b−c}
z^{a+b+c} = ![2, a−b−c, a+b−c, a+b+c]. ⟨…⟩ is the Z_p-submodule generated (l. 56).
Hypotheses of §4.3 on the parameters: a + b ≡ 0 (mod p) with m = ord_p(a+b) finite (so a + b ≠ 0
and ‖a+b‖ < 1), a − c and b + c units (l. 1110).
Deviations from the paper: the other hypotheses of §4.3 (dim A(k)/p ≤ 1, Cor. 4.1.6(ii)) constrain
which (a, b, c) occur; they are not included — the asserted equality of submodules involves a, b, c
only.
-/

namespace PaperAudit.C87

def claim : Prop :=
  ∀ (p : ℕ) [Fact p.Prime], p ≠ 2 → ∀ a b c : ℤ_[p],
    a + b ≠ 0 → ‖a + b‖ < 1 → ‖a - c‖ = 1 → ‖b + c‖ = 1 →
    Submodule.span ℤ_[p]
        ({![1, a - c, 0, 0], ![0, 1, -1, 1], ![0, 1, 1, 0]} : Set (Fin 4 → ℤ_[p])) =
      Submodule.span ℤ_[p]
        ({![2, a - b - c, a + b - c, a + b + c], ![0, 1, -1, 1], ![0, 1, 1, 0]} :
          Set (Fin 4 → ℤ_[p]))

end PaperAudit.C87

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C87.lean): DO NOT EDIT ====

namespace PaperAudit.C87

instance : Fact (Nat.Prime 3) := ⟨by norm_num⟩

noncomputable abbrev pr (i : Fin 4) : (Fin 4 → ℤ_[3]) →ₗ[ℤ_[3]] ℤ_[3] :=
  LinearMap.proj (R := ℤ_[3]) (φ := fun _ : Fin 4 => ℤ_[3]) i

theorem n1 (k : ℤ) : ‖((k:ℤ):ℤ_[3])‖ < 1 ↔ (3:ℤ) ∣ k := by
  simp [PadicInt.norm_int_lt_one_iff_dvd (p := 3) k]

theorem refuted : ¬ claim := by
  intro hc
  have hab : (1:ℤ_[3]) + 2 ≠ 0 := by norm_num
  have hn3 : ‖(1:ℤ_[3]) + 2‖ < 1 := by
    have e : (1:ℤ_[3]) + 2 = ((3:ℤ):ℤ_[3]) := by norm_num
    rw [e]; exact (n1 3).2 (dvd_refl _)
  have hn1 : ‖(1:ℤ_[3]) - 0‖ = 1 := by simp
  have hn2 : ‖(2:ℤ_[3]) + 0‖ = 1 := by
    rw [add_zero]
    refine le_antisymm (PadicInt.norm_le_one _) (not_lt.1 fun hlt => ?_)
    have e : (2:ℤ_[3]) = ((2:ℤ):ℤ_[3]) := by norm_num
    rw [e] at hlt
    have := (n1 2).1 hlt
    omega
  have h := hc 3 (by norm_num) 1 2 0 hab hn3 hn1 hn2
  let ℓ : (Fin 4 → ℤ_[3]) →ₗ[ℤ_[3]] ℤ_[3] :=
    pr 1 - pr 0 - pr 2 - (2:ℤ_[3]) • pr 3
  have hv : ![2, (1:ℤ_[3]) - 2 - 0, 1 + 2 - 0, 1 + 2 + 0] ∈ Submodule.span ℤ_[3]
        ({![1, (1:ℤ_[3]) - 0, 0, 0], ![0, 1, -1, 1], ![0, 1, 1, 0]} : Set (Fin 4 → ℤ_[3])) := by
    rw [h]; exact Submodule.subset_span (by simp)
  have hle : Submodule.span ℤ_[3]
        ({![1, (1:ℤ_[3]) - 0, 0, 0], ![0, 1, -1, 1], ![0, 1, 1, 0]} : Set (Fin 4 → ℤ_[3])) ≤ LinearMap.ker ℓ := by
    rw [Submodule.span_le]
    intro v hv
    simp only [Set.mem_insert_iff, Set.mem_singleton_iff] at hv
    rcases hv with rfl | rfl | rfl <;> simp [ℓ, pr] <;> norm_num
  have := hle hv
  simp [ℓ, pr] at this
  have e : (-12 : ℤ_[3]) = 0 := by linear_combination this
  norm_num at e

end PaperAudit.C87
