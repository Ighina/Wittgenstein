import Mathlib

/-!
Claim C31 — step (2.14)→(2.15) in the proof of Lemma 2.5, §2.3, paper lines 426–433.

Verbatim: "c_{i, j} \frac{(-1)^{i+j} i! j! f(x)g(x)\Omega_x}{...} \tag{2.15} =
\frac{b_{i, j} \cdot e}{2\pi\sqrt{-1}} \int ..." with
c_{i,j} = \frac{(-1)^{\frac{i(i+1)}{2} + \frac{j(j+1)}{2} + n-1 + j^2}}{i!j!} e (l. 388) and
b_{i,j} = (-1)^{\frac{i(i+1)}{2} + \frac{j(j+1)}{2} + j^2} (l. 326).

Translation: the scalar identity c_{i,j} · (−1)^{i+j} i! j! = b_{i,j} · e in ℚ, for naturals
with i + j = n − 1 (l. 349). (The common factor 1/(2π√−1) ∫ f g Ω/∏G_k is the same on both
sides.)
Deviations from the paper: `1 ≤ n` so that n − 1 is not truncated.
-/

namespace PaperAudit.C31

/-- The paper's sign `b_{i,j} = (-1)^{i(i+1)/2 + j(j+1)/2 + j^2}` (2.11). `i*(i+1)` is even, so
the natural-number division is exact. -/
def bsign (i j : ℕ) : ℤ := (-1) ^ (i * (i + 1) / 2 + j * (j + 1) / 2 + j ^ 2)

def claim : Prop :=
  ∀ (n i j e : ℕ), 1 ≤ n → i + j = n - 1 →
    let c : ℚ := (-1) ^ (i * (i + 1) / 2 + j * (j + 1) / 2 + (n - 1) + j ^ 2) * e /
      ((i.factorial : ℚ) * j.factorial)
    c * (-1) ^ (i + j) * i.factorial * j.factorial = (bsign i j : ℚ) * e

end PaperAudit.C31

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C31.lean): DO NOT EDIT ====

namespace PaperAudit.C31

-- Helper lemmas may go here. Finish with EXACTLY ONE of:
--   theorem proved  : claim   := by ...
--   theorem refuted : ¬ claim := by ...
-- Optional extras, reported but never a substitute for the two above:
--   theorem nonvacuous : <the hypotheses of `claim` are jointly satisfiable> := ...
--   theorem repaired   : <claim with the missing hypothesis added>          := ...


theorem proved : claim := by
  intro n i j e hn h
  intro c
  have hf : (i.factorial : ℚ) ≠ 0 := by exact_mod_cast i.factorial_ne_zero
  have hg : (j.factorial : ℚ) ≠ 0 := by exact_mod_cast j.factorial_ne_zero
  simp only [c, bsign]
  push_cast
  rw [h, pow_add, pow_add, pow_add]
  field_simp
  have h2 : ((-1:ℚ) ^ (n - 1)) ^ 2 = 1 := by
    rw [← pow_mul, mul_comm, pow_mul]; simp
  rw [h2]
  ring

end PaperAudit.C31
