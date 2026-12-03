import Mathlib

/-!
Claim C30 — dominant monomial identity in the proof of Lemma 4.4, §4.1, paper lines 575–578.

Verbatim (l. 576–578): "Since the dominant monomial for \( \mathcal{M}[a, b] \) is equal to
\prod_{k, p_a < p_a + k b_i \leq p_b} Y_{i, p_a + k b_i} = z_{i_a, p_a} / z_{i_b, p_b}"
Definition (l. 461): "z_{i,r} = \prod_{k \geq 0, \, r + k b_{ii} \leq 0} Y_{i, r + k b_{ii}}".

Translation: simply-laced (l. 13), so b_i = b_ii = 2. For an i-box, i_a = i_b = i, so every
monomial involved is in the variables Y_{i,n} of one colour and is the (multiplicity-free) set of
its indices n ∈ ℤ. `zIdx r` is the index set of z_{i,r}: {r + 2k | k ≥ 0, r + 2k ≤ 0}.
Since p_a ≤ p_b ≤ 0 with p_b − p_a even, z_{i,p_b} divides z_{i,p_a} and the quotient monomial
has index set `zIdx pa \ zIdx pb`. The left side is {p_a + 2k | p_a < p_a + 2k ≤ p_b}.
Hypotheses: p_a ≤ p_b (an i-box, a ≤ b, and p increases along a colour, l. 163), p_b ≤ 0
((i_b,p_b) ∈ W⁻, the z-variables are only defined there, l. 459), p_b − p_a even (l. 163).
Deviations from the paper: none beyond the encoding of monomials as index sets.
-/

namespace PaperAudit.C30

/-- Index set of `z_{i,r}` (with `b_ii = 2`). -/
def zIdx (r : ℤ) : Finset ℤ := (Finset.Icc r 0).filter (fun x => (x - r) % 2 = 0)

/-- Index set of `∏_{k, p_a < p_a + 2k ≤ p_b} Y_{i, p_a + 2k}`. -/
def lhsIdx (pa pb : ℤ) : Finset ℤ := (Finset.Ioc pa pb).filter (fun x => (x - pa) % 2 = 0)

def claim : Prop :=
  ∀ pa pb : ℤ, pa ≤ pb → pb ≤ 0 → (pb - pa) % 2 = 0 →
    lhsIdx pa pb = zIdx pa \ zIdx pb

end PaperAudit.C30

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C30.lean): DO NOT EDIT ====

namespace PaperAudit.C30

theorem refuted : ¬ claim := by
  intro h
  have := h (-2) 0 (by norm_num) (by norm_num) (by norm_num)
  revert this
  decide

end PaperAudit.C30
