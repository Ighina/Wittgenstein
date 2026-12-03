import Mathlib

/-!
Claim C11 — §III.B, paper lines 82–99.

Verbatim: "If we allow the discrete waveform f_{b,n} to depend on the data symbols of blocks b−1, b, and b+1 … d ∈ {1, …, |A|²}"

Translation: The waveform depends on the pair of phase jumps (b−1→b, b→b+1); the number of such pairs is |jumps A|², claimed to equal |A|².
Deviations from the paper: Dependence only through the two phase jumps (implicit, l. 82).
-/

open scoped Matrix

namespace PaperAudit.C11

/-- Regular `M`-PSK constellation with rotation `c`. -/
noncomputable def psk (M : ℕ) (c : ℂ) : Finset ℂ :=
  (Finset.range M).image (fun k => c * Complex.exp (2 * Real.pi * Complex.I / M) ^ k)

/-- The set of phase jumps `a' / a` between constellation points. -/
noncomputable def jumps (A : Finset ℂ) : Finset ℂ := (A ×ˢ A).image (fun p => p.2 / p.1)

def claim : Prop :=
  ∀ (M : ℕ) (c : ℂ), 0 < M → ‖c‖ = 1 →
    (jumps (psk M c) ×ˢ jumps (psk M c)).card = (psk M c).card ^ 2

end PaperAudit.C11

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C11.lean): DO NOT EDIT ====

namespace PaperAudit.C11


lemma pskcard (M : ℕ) (c : ℂ) (hM : 0 < M) (hc : c ≠ 0) : (psk M c).card = M := by
  have hp : IsPrimitiveRoot (Complex.exp (2 * Real.pi * Complex.I / M)) M :=
    Complex.isPrimitiveRoot_exp M hM.ne'
  unfold psk
  rw [Finset.card_image_of_injOn, Finset.card_range]
  intro i hi j hj h
  simp only [Finset.coe_range, Set.mem_Iio] at hi hj
  have := mul_left_cancel₀ hc h
  exact hp.pow_inj hi hj this

lemma jumps_eq (M : ℕ) (c : ℂ) (hM : 0 < M) (hc : c ≠ 0) :
    jumps (psk M c) = (Finset.range M).image (fun k => Complex.exp (2 * Real.pi * Complex.I / M) ^ k) := by
  set ω := Complex.exp (2 * Real.pi * Complex.I / M) with hω
  have hp : IsPrimitiveRoot ω M := Complex.isPrimitiveRoot_exp M hM.ne'
  have hω0 : ω ≠ 0 := hp.ne_zero hM.ne'
  ext z
  simp only [jumps, psk, Finset.mem_image, Finset.mem_product, Finset.mem_range, Prod.exists]
  constructor
  · rintro ⟨a, b, ⟨⟨j, hj, rfl⟩, ⟨k, hk, rfl⟩⟩, rfl⟩
    have e : c * ω ^ k / (c * ω ^ j) = ω ^ k / ω ^ j := by field_simp
    rw [e]
    rcases le_or_gt j k with h | h
    · refine ⟨k - j, by omega, ?_⟩
      rw [pow_sub₀ _ hω0 h, div_eq_mul_inv]
    · refine ⟨k + M - j, by omega, ?_⟩
      have : ω ^ (k + M - j) * ω ^ j = ω ^ k := by
        rw [← pow_add, show k + M - j + j = k + M by omega, pow_add, hp.pow_eq_one, mul_one]
      field_simp
      first | exact this | exact this.symm
  · rintro ⟨i, hi, rfl⟩
    refine ⟨c * ω ^ 0, c * ω ^ i, ⟨⟨0, hM, rfl⟩, ⟨i, hi, rfl⟩⟩, ?_⟩
    field_simp

lemma jumpscard (M : ℕ) (c : ℂ) (hM : 0 < M) (hc : c ≠ 0) : (jumps (psk M c)).card = M := by
  have hp : IsPrimitiveRoot (Complex.exp (2 * Real.pi * Complex.I / M)) M :=
    Complex.isPrimitiveRoot_exp M hM.ne'
  rw [jumps_eq M c hM hc, Finset.card_image_of_injOn, Finset.card_range]
  intro i hi j hj h
  simp only [Finset.coe_range, Set.mem_Iio] at hi hj
  exact hp.pow_inj hi hj h

theorem proved : claim := by
  intro M c hM hc
  have hc0 : c ≠ 0 := by intro h; simp [h] at hc
  rw [Finset.card_product, jumpscard M c hM hc0, pskcard M c hM hc0]; ring

end PaperAudit.C11
