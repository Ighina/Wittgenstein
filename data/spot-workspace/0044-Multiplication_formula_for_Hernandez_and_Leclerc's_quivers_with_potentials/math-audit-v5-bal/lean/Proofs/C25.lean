import Mathlib

/-!
Claim C25 — Theorem 4.1 prefactor vs. (4.1), §4, paper lines 431–438 and 490–495.

Verbatim (4.1), l. 434: "m = \prod_{j=0}^{k-1} Y_{i, r+j b_i}, \qquad (i \in I, r \in \mathbb{Z}, k \geq 1)"
and "L(m) is called Kirillov-Reshetikhin module, and usually denoted by W^{(i)}_{k,r}".
Verbatim Theorem 4.1, l. 492: "\chi_q^-\left( W_{k, r - (2k-1)d_i}^{(i)} \right) =
\left( \prod_{s=1}^k Y_{i, r - (2s-1) d_i} \right) F_{K_{i, r}^{(i)}}"

Claim: the highest monomial of W^{(i)}_{k, r−(2k−1)d_i}, given by (4.1), equals the prefactor
∏_{s=1}^k Y_{i, r−(2s−1)d_i} (the F-polynomial has constant term 1, so the prefactor must be the
highest monomial).

Translation: the colour i is fixed, so a monomial ∏ Y_{i,n} is the multiset of its indices n ∈ ℤ.
b_i = b_ii = 2 d_i (the HL16 convention; b_i is not defined in the paper). `d` is d_i.
Deviations from the paper: b_i = 2 d_i supplied (undefined in the paper); k ranges over ℕ (l. 490
says k ∈ ℕ; for k = 0 both sides are the empty monomial).
-/

namespace PaperAudit.C25

/-- Indices of the KR monomial (4.1) of `W^{(i)}_{k, r₀}` with `b_i = 2 d`. -/
def krIndices (d r₀ : ℤ) (k : ℕ) : Multiset ℤ :=
  (Multiset.range k).map (fun j : ℕ => r₀ + (j : ℤ) * (2 * d))

/-- Indices of the prefactor `∏_{s=1}^k Y_{i, r - (2s-1) d}` of Theorem 4.1. -/
def prefactorIndices (d r : ℤ) (k : ℕ) : Multiset ℤ :=
  (Multiset.Icc 1 k).map (fun s : ℕ => r - (2 * (s : ℤ) - 1) * d)

def claim : Prop :=
  ∀ (d r : ℤ) (k : ℕ),
    krIndices d (r - (2 * (k : ℤ) - 1) * d) k = prefactorIndices d r k

end PaperAudit.C25

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C25.lean): DO NOT EDIT ====

namespace PaperAudit.C25

theorem proved : claim := by
  intro d r k
  unfold krIndices prefactorIndices
  have h1 : (Multiset.range k).map (fun j : ℕ => k - j) = Multiset.Icc 1 k := by
    rw [Multiset.Nodup.ext]
    · intro a
      simp only [Multiset.mem_map, Multiset.mem_range, Multiset.mem_Icc]
      constructor
      · rintro ⟨j, hj, rfl⟩; omega
      · intro h; exact ⟨k - a, by omega, by omega⟩
    · refine Multiset.Nodup.map_on ?_ (Multiset.nodup_range k)
      intro x hx y hy hxy
      simp only [Multiset.mem_range] at hx hy
      omega
    · exact Multiset.nodup_Icc
  rw [← h1, Multiset.map_map]
  apply Multiset.map_congr rfl
  intro j hj
  simp only [Multiset.mem_range] at hj
  simp only [Function.comp]
  have : ((k - j : ℕ) : ℤ) = (k : ℤ) - j := by omega
  rw [this]
  ring

end PaperAudit.C25
