import Mathlib

/-!
Claim C18 — Remark 2.20, paper lines 281–284.

Verbatim: "If A is a finite flat group scheme over Spec(K), then by using (6), we obtain that
χ_fl(Spec(K), A) = χ(Γ, H^2_fl(K_∞, A)) × χ(Γ, H^0_fl(K_∞, A)) / χ(Γ, H^1_fl(K_∞, A))".

Translation (order bookkeeping): Γ ≅ ℤ_p has cohomological dimension 1, so the
Hochschild–Serre spectral sequence (6) degenerates into short exact sequences
0 → H^1(Γ, H^{n-1}_fl(K_∞,A)) → H^n_fl(K,A) → H^0(Γ, H^n_fl(K_∞,A)) → 0.
Write h0 i = #H^0(Γ, H^i_fl(K_∞,A)), h1 i = #H^1(Γ, H^i_fl(K_∞,A)) (i = 0,1,2) and
c n = #H^n_fl(K,A) (n = 0..3), with H^i_fl(K_∞,A) = 0 for i ≥ 3 (implicit). Then
c 0 = h0 0, c 1 = h1 0 · h0 1, c 2 = h1 1 · h0 2, c 3 = h1 2, and
χ_fl = c0 · c2 / (c1 · c3) (Definition 2.19), χ(Γ, H^i) = h0 i / h1 i (Definition 2.16).
Deviations from the paper: the spectral-sequence exact sequences and the vanishing of
H^{≥3}_fl(K_∞, A) enter as hypotheses on the (finite, positive) orders.
-/

namespace PaperAudit.C18

def claim : Prop :=
  ∀ (h0 h1 : Fin 3 → ℕ) (c : Fin 4 → ℕ),
    (∀ i, 0 < h0 i) → (∀ i, 0 < h1 i) →
    c 0 = h0 0 → c 1 = h1 0 * h0 1 → c 2 = h1 1 * h0 2 → c 3 = h1 2 →
    ((c 0 : ℚ) / c 1 * c 2 / c 3) =
      ((h0 2 : ℚ) / h1 2) * ((h0 0 : ℚ) / h1 0) / ((h0 1 : ℚ) / h1 1)

end PaperAudit.C18
