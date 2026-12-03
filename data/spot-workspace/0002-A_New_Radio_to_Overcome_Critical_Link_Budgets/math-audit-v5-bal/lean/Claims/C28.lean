import Mathlib

/-!
Claim C28 — §VII, paper line 274 (version 2, after statement audit S2).

Verbatim: "Due to a space-time transmit signal matrix with full rank, coherent combining can be performed at any receiver side, irrespective of location."

Translation: the MA-TISK space-time matrix of one block, oversampled (eqs. (3), (6), (7)):
`diag(x_b) · F^{(S)}`, where row n of `F^{(S)}` (length S·T) is the complex sinusoid
exp(2πj s n/(S N)) for L_s ≤ s < S·T − L_e and arbitrary unit-modulus values q_{n,s}
elsewhere (eq. (7): the q are "to be optimized", no further constraint is stated).
Data symbols are PSK (unit modulus, l. 72). Full rank = rank N.
Deviations from the paper: S·T is the product of naturals S, T (the paper's example has
non-integer T with integer S·T; only the product matters). L_s + L_e < S·T is stated
at l. 99. The q's are quantified universally (any choice the optimiser might return).
-/

open scoped Matrix

namespace PaperAudit.C28

/-- Row `n`, sample `s` of the oversampled MA-TISK waveform matrix of eq. (7). -/
noncomputable def waveform (S T N Ls Le : ℕ) (q : Fin N → Fin (S * T) → ℂ) :
    Matrix (Fin N) (Fin (S * T)) ℂ :=
  fun n s => if Ls ≤ (s : ℕ) ∧ (s : ℕ) < S * T - Le then
      Complex.exp (2 * Real.pi * Complex.I * (((s : ℕ) : ℂ) * ((n : ℕ) : ℂ) / ((S : ℂ) * (N : ℂ))))
    else q n s

def claim : Prop :=
  ∀ (S T N Ls Le : ℕ) (x : Fin N → ℂ) (q : Fin N → Fin (S * T) → ℂ),
    1 ≤ N → 1 ≤ S → Ls + Le < S * T →
    (∀ n, ‖x n‖ = 1) → (∀ n s, ‖q n s‖ = 1) →
    (Matrix.diagonal x * waveform S T N Ls Le q).rank = N

end PaperAudit.C28
