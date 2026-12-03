import Mathlib

/-!
Claim C08 — Corollary 2.3, paper lines 276-284.

Verbatim: "W_{ij} = \sum_{p=1}^i \frac{1}{p} - \sum_{p=1}^{n-i} \frac{1}{p}, i = j; \frac{(-1)^{j-i} \binom{n}{i}}{j-i} \binom{n}{j}^{-1}, i \neq j"

Translation: c_i = i; V, H as in (1.1).
Deviations from the paper: `1 ≤ n` not required.
-/

namespace PaperAudit.C08

/-- Vandermonde matrix `V_{kj} = c_j ^ k` (paper l. 20-24), rows indexed by the power. -/
def V (n : ℕ) (c : ℕ → ℝ) : Matrix (Fin (n + 1)) (Fin (n + 1)) ℝ :=
  Matrix.of fun k j => c (j : ℕ) ^ (k : ℕ)

/-- The matrix `H` of (1.1): entries `H_{i,i-1} = i`, zero elsewhere. -/
def H (n : ℕ) : Matrix (Fin (n + 1)) (Fin (n + 1)) ℝ :=
  Matrix.of fun i j => if (j : ℕ) + 1 = (i : ℕ) then ((i : ℕ) : ℝ) else 0

def claim : Prop :=
  ∀ (n : ℕ) (i j : Fin (n + 1)),
      ((V n (fun k => (k : ℝ)))⁻¹ * H n * V n (fun k => (k : ℝ))) i j =
        if i = j then
          (∑ p ∈ Finset.Icc 1 (i : ℕ), (1 : ℝ) / p) - ∑ p ∈ Finset.Icc 1 (n - (i : ℕ)), (1 : ℝ) / p
        else
          (-1 : ℝ) ^ ((j : ℤ) - (i : ℤ)) * (n.choose i : ℝ) / (((j : ℕ) : ℝ) - ((i : ℕ) : ℝ)) *
            ((n.choose j : ℝ))⁻¹

end PaperAudit.C08

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C08.lean): DO NOT EDIT ====

namespace PaperAudit.C08

open Finset Polynomial

lemma base (i : ℕ) : ∑ k ∈ range i, (1:ℝ) / ((i:ℝ) - k) = ∑ p ∈ Icc 1 i, (1:ℝ) / p := by
  apply Finset.sum_nbij' (fun k => i - k) (fun p => i - p)
  · intro k hk; simp at hk ⊢; omega
  · intro k hk; simp at hk ⊢; omega
  · intro k hk; simp at hk; omega
  · intro k hk; simp at hk; omega
  · intro k hk; simp at hk; rw [Nat.cast_sub (by omega)]

lemma mainH (i m : ℕ) : ∑ k ∈ (range (i + m + 1)).erase i, (1:ℝ) / ((i:ℝ) - k) =
    (∑ p ∈ Icc 1 i, (1:ℝ) / p) - ∑ p ∈ Icc 1 m, (1:ℝ) / p := by
  induction m with
  | zero =>
    have : (range (i + 0 + 1)).erase i = range i := by ext x; simp; omega
    rw [this, base]; simp
  | succ m ih =>
    have : (range (i + (m+1) + 1)).erase i = insert (i+m+1) ((range (i + m + 1)).erase i) := by
      ext x; simp; omega
    rw [this, Finset.sum_insert (by simp), ih, Finset.sum_Icc_succ_top (by omega)]
    push_cast
    have : (i:ℝ) - (i + m + 1) = -(m+1) := by ring
    rw [this]
    field_simp
    ring

lemma prodBase (i : ℕ) : ∏ k ∈ range i, ((i:ℝ) - k) = (i.factorial : ℝ) := by
  have : ∏ k ∈ range i, ((i:ℝ) - k) = ∏ p ∈ Icc 1 i, (p:ℝ) := by
    apply Finset.prod_nbij' (fun k => i - k) (fun p => i - p)
    · intro k hk; simp at hk ⊢; omega
    · intro k hk; simp at hk ⊢; omega
    · intro k hk; simp at hk; omega
    · intro k hk; simp at hk; omega
    · intro k hk; simp at hk; rw [Nat.cast_sub (by omega)]
  rw [this, ← Nat.cast_prod, ← Finset.Ico_add_one_right_eq_Icc, Finset.prod_Ico_id_eq_factorial]

lemma Qmain (i m : ℕ) : ∏ k ∈ (range (i + m + 1)).erase i, ((i:ℝ) - k) =
    (-1:ℝ)^m * i.factorial * m.factorial := by
  induction m with
  | zero =>
    have : (range (i + 0 + 1)).erase i = range i := by ext x; simp; omega
    rw [this, prodBase]; simp
  | succ m ih =>
    have : (range (i + (m+1) + 1)).erase i = insert (i+m+1) ((range (i + m + 1)).erase i) := by
      ext x; simp; omega
    rw [this, Finset.prod_insert (by simp), ih]
    push_cast
    have : (i:ℝ) - (i + m + 1) = -(m+1) := by ring
    rw [this, Nat.factorial_succ]
    push_cast
    rw [pow_succ]; ring

lemma Q (n i : ℕ) (hi : i ≤ n) : ∏ k ∈ (range (n + 1)).erase i, ((i:ℝ) - k) =
    (-1:ℝ)^(n - i) * i.factorial * (n - i).factorial := by
  obtain ⟨m, rfl⟩ := Nat.exists_eq_add_of_le hi
  rw [Qmain, show i + m - i = m by omega]

end PaperAudit.C08

namespace PaperAudit.C08

open Finset Polynomial

lemma basis_eq' (n : ℕ) (c : ℕ → ℝ) (i : ℕ) :
    Lagrange.basis (range (n+1)) c i =
      C ((∏ k ∈ (range (n+1)).erase i, (c i - c k))⁻¹) *
        ∏ k ∈ (range (n+1)).erase i, (X - C (c k)) := by
  unfold Lagrange.basis Lagrange.basisDivisor
  rw [Finset.prod_mul_distrib, ← Finset.prod_inv_distrib, map_prod C]

noncomputable def Wn (n : ℕ) (c : ℕ → ℝ) (i j : ℕ) : ℝ :=
  if i ≠ j then
    (1 / (c j - c i)) * (∏ k ∈ (Finset.range (n + 1)).erase j, (c j - c k)) /
      ∏ k ∈ (Finset.range (n + 1)).erase i, (c i - c k)
  else ∑ k ∈ (Finset.range (n + 1)).erase i, 1 / (c i - c k)

lemma deriv_basis (n : ℕ) (c : ℕ → ℝ) (hc : ∀ a ≤ n, ∀ b ≤ n, c a = c b → a = b)
    (i j : ℕ) (hi : i ≤ n) (hj : j ≤ n) :
    (derivative (Lagrange.basis (range (n+1)) c i)).eval (c j) = Wn n c i j := by
  have hne : ∀ a ≤ n, ∀ b ≤ n, a ≠ b → c a - c b ≠ 0 := by
    intro a ha b hb hab h
    exact hab (hc a ha b hb (sub_eq_zero.mp h))
  have hD : ∀ m ≤ n, ∏ k ∈ (range (n+1)).erase m, (c m - c k) ≠ 0 := by
    intro m hm
    rw [Finset.prod_ne_zero_iff]
    intro k hk
    simp only [mem_erase, mem_range] at hk
    exact hne m hm k (by omega) (fun h => hk.1 h.symm)
  rw [basis_eq', derivative_C_mul]
  simp only [derivative_prod_finset, derivative_sub, derivative_X, derivative_C, sub_zero,
    mul_one, eval_mul, eval_C, eval_finset_sum, eval_prod, eval_sub, eval_X]
  unfold Wn
  by_cases hij : i = j
  · subst hij
    simp only [ne_eq, not_true_eq_false, if_false]
    rw [Finset.mul_sum]
    apply Finset.sum_congr rfl
    intro a ha
    have ha' : a ≤ n ∧ a ≠ i := by
      simp only [mem_erase, mem_range] at ha; omega
    have h1 := Finset.mul_prod_erase ((range (n+1)).erase i) (fun b => c i - c b) ha
    have h2 := hne i hi a ha'.1 (Ne.symm ha'.2)
    have h3 := hD i hi
    field_simp
    rw [← h1]
    ring
  · simp only [ne_eq, hij, not_false_eq_true, if_true]
    have hjm : j ∈ (range (n+1)).erase i := by simp [mem_erase, mem_range]; omega
    rw [Finset.sum_eq_single j]
    · have h1 := Finset.mul_prod_erase ((range (n+1)).erase j) (fun b => c j - c b)
        (show i ∈ (range (n+1)).erase j by simp [mem_erase, mem_range]; omega)
      rw [Finset.erase_right_comm] at h1
      have h2 := hne j hj i hi (Ne.symm hij)
      have h3 := hD i hi
      rw [← h1]
      field_simp
    · intro b hb hbj
      rw [Finset.prod_eq_zero_iff]
      refine ⟨j, ?_, sub_self _⟩
      simp only [mem_erase, mem_range] at hb ⊢
      omega
    · intro h; exact absurd hjm h

lemma key (n : ℕ) (c : ℕ → ℝ) (hc : ∀ a ≤ n, ∀ b ≤ n, c a = c b → a = b) (k : ℕ) (hk : k ≤ n)
    (j : ℕ) :
    ∑ i ∈ range (n+1), c i ^ k * (derivative (Lagrange.basis (range (n+1)) c i)).eval (c j)
      = k * c j ^ (k-1) := by
  have hinj : Set.InjOn c (range (n+1) : Finset ℕ) := by
    intro a ha b hb h
    simp only [coe_range, Set.mem_Iio] at ha hb
    exact hc a (by omega) b (by omega) h
  have hdeg : (X ^ k : ℝ[X]).degree < (range (n+1)).card := by
    rw [degree_X_pow]; simp; exact_mod_cast Nat.lt_succ_of_le hk
  have h1 := Lagrange.eq_interpolate hinj hdeg
  have h2 := congrArg (fun p => (derivative p).eval (c j)) h1
  simp only [Lagrange.interpolate_apply, derivative_sum, derivative_mul, derivative_C, zero_mul,
    zero_add, eval_finset_sum, eval_mul, eval_C, eval_pow, eval_X, derivative_X_pow] at h2
  simpa using h2.symm

lemma matrix_eq (n : ℕ) (c : ℕ → ℝ) (hc : ∀ a ≤ n, ∀ b ≤ n, c a = c b → a = b) :
    (V n c)⁻¹ * H n * V n c = Matrix.of fun i j : Fin (n+1) => Wn n c i j := by
  have hdet : IsUnit (V n c).det := by
    have : V n c = (Matrix.vandermonde fun j : Fin (n+1) => c j).transpose := by
      ext a b; simp [V, Matrix.vandermonde]
    rw [this, isUnit_iff_ne_zero, Matrix.det_transpose, Matrix.det_vandermonde_ne_zero_iff]
    intro a b h
    exact Fin.ext (hc a (by omega) b (by omega) h)
  have hVW : V n c * Matrix.of (fun i j : Fin (n+1) => Wn n c i j) = H n * V n c := by
    ext k j
    simp only [Matrix.mul_apply, V, H, Matrix.of_apply]
    have e1 : ∑ i : Fin (n+1), c i ^ (k:ℕ) * Wn n c i j
        = ∑ i ∈ range (n+1), c i ^ (k:ℕ) * Wn n c i j :=
      Fin.sum_univ_eq_sum_range (fun i => c i ^ (k:ℕ) * Wn n c i j) (n+1)
    have e2 : ∑ m : Fin (n+1), (if (m:ℕ) + 1 = (k:ℕ) then ((k:ℕ):ℝ) else 0) * c j ^ (m:ℕ)
        = ∑ m ∈ range (n+1), (if m + 1 = (k:ℕ) then ((k:ℕ):ℝ) else 0) * c j ^ m :=
      Fin.sum_univ_eq_sum_range (fun m => (if m + 1 = (k:ℕ) then ((k:ℕ):ℝ) else 0) * c j ^ m) (n+1)
    rw [e1, e2]
    have hk : (k:ℕ) ≤ n := Nat.lt_succ_iff.mp k.isLt
    have hj : (j:ℕ) ≤ n := Nat.lt_succ_iff.mp j.isLt
    have e3 : ∑ i ∈ range (n+1), c i ^ (k:ℕ) * Wn n c i j
        = ∑ i ∈ range (n+1), c i ^ (k:ℕ) *
            (derivative (Lagrange.basis (range (n+1)) c i)).eval (c j) := by
      apply Finset.sum_congr rfl
      intro i hi
      rw [deriv_basis n c hc i j (by simp at hi; omega) hj]
    rw [e3, key n c hc k hk j]
    rcases Nat.eq_zero_or_pos (k:ℕ) with h0 | hpos
    · rw [h0]; simp
    · obtain ⟨k', hk'⟩ : ∃ k', (k:ℕ) = k' + 1 := ⟨(k:ℕ) - 1, by omega⟩
      rw [hk']
      simp only [Nat.add_right_cancel_iff, ite_mul, zero_mul]
      rw [Finset.sum_ite_eq' (range (n+1)) k' (fun m => ((k'+1 : ℕ) : ℝ) * c j ^ m)]
      have : k' ∈ range (n+1) := by simp; omega
      simp [this]
  rw [Matrix.mul_assoc, ← hVW, ← Matrix.mul_assoc, Matrix.nonsing_inv_mul _ hdet, Matrix.one_mul]

-- (-1)^(n-j) / (-1)^(n-i) = (-1)^(j-i) as an integer power.
lemma sgn (n i j : ℕ) (hi : i ≤ n) (hj : j ≤ n) :
    (-1:ℝ)^(n-j) / (-1)^(n-i) = (-1:ℝ)^((j:ℤ)-(i:ℤ)) := by
  rw [zpow_sub₀ (by norm_num), zpow_natCast, zpow_natCast]
  have hu : ∀ k : ℕ, (-1:ℝ)^k * (-1)^k = 1 := fun k => by
    rw [← pow_add, ← two_mul, pow_mul]; simp
  have hA : (-1:ℝ)^(n-i) * (-1)^i = (-1)^n := by rw [← pow_add]; congr 1; omega
  have hB : (-1:ℝ)^(n-j) * (-1)^j = (-1)^n := by rw [← pow_add]; congr 1; omega
  have hx := hu i
  have hy := hu j
  rw [div_eq_div_iff (by positivity) (by positivity)]
  linear_combination ((-1:ℝ)^i*(-1)^j) * hB - ((-1:ℝ)^(n-j)*(-1)^i) * hy - ((-1:ℝ)^i*(-1)^j) * hA + ((-1:ℝ)^j*(-1)^(n-i)) * hx

theorem proved : claim := by
  intro n i j
  have hinj : ∀ a ≤ n, ∀ b ≤ n, (fun k : ℕ => (k:ℝ)) a = (fun k : ℕ => (k:ℝ)) b → a = b := by
    intro a _ b _ h; simpa using h
  rw [matrix_eq n _ hinj]
  have hi : (i:ℕ) ≤ n := Nat.lt_succ_iff.mp i.isLt
  have hj : (j:ℕ) ≤ n := Nat.lt_succ_iff.mp j.isLt
  simp only [Matrix.of_apply, Wn, ne_eq, Fin.ext_iff]
  by_cases hij : (i:ℕ) = j
  · have hij' : i = j := Fin.ext hij
    simp only [hij, if_true, not_true_eq_false, if_false]
    have := mainH (j:ℕ) (n - j)
    rw [show (j:ℕ) + (n - j) + 1 = n + 1 by omega] at this
    exact this
  · have hij' : ¬ i = j := fun h => hij (by rw [h])
    simp only [hij, hij', if_false, not_false_eq_true, if_true]
    rw [Q n i hi, Q n j hj, Nat.cast_choose ℝ hi, Nat.cast_choose ℝ hj, ← sgn n i j hi hj]
    have hne : ((j:ℕ):ℝ) - (i:ℕ) ≠ 0 := sub_ne_zero.mpr (by exact_mod_cast Ne.symm hij)
    have h1 : ∀ k : ℕ, (-1:ℝ)^k ≠ 0 := fun k => by positivity
    have h2 := h1 (n-i)
    have h3 := h1 (n-j)
    have f1 := Nat.factorial_ne_zero i
    have f2 := Nat.factorial_ne_zero j
    have f3 := Nat.factorial_ne_zero (n-i)
    have f4 := Nat.factorial_ne_zero (n-j)
    simp only [Nat.cast_ne_zero] at *
    field_simp

end PaperAudit.C08
