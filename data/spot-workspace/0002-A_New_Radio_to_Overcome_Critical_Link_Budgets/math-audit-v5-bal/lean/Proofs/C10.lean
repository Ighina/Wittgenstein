import Mathlib

/-!
Claim C10 — §III.B, paper line 82.

Verbatim: "Note that for any regular PSK constellation A there are only as many possible phase jumps as there are constellation points."

Translation: Regular M-PSK: A = {c·ω^k : k < M}, |c| = 1, ω = exp(2πi/M). Phase jump from a to a' is the ratio a'/a.
Deviations from the paper: none
-/

open scoped Matrix

namespace PaperAudit.C10

/-- Regular `M`-PSK constellation with rotation `c`. -/
noncomputable def psk (M : ℕ) (c : ℂ) : Finset ℂ :=
  (Finset.range M).image (fun k => c * Complex.exp (2 * Real.pi * Complex.I / M) ^ k)

/-- The set of phase jumps `a' / a` between constellation points. -/
noncomputable def jumps (A : Finset ℂ) : Finset ℂ := (A ×ˢ A).image (fun p => p.2 / p.1)

def claim : Prop :=
  ∀ (M : ℕ) (c : ℂ), 0 < M → ‖c‖ = 1 → (jumps (psk M c)).card = (psk M c).card

end PaperAudit.C10

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C10.lean): DO NOT EDIT ====

namespace PaperAudit.C10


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
  rw [jumpscard M c hM hc0, pskcard M c hM hc0]

end PaperAudit.C10
