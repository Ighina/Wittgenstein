import Mathlib

/-!
Claim C22 — Remark 3.6, paper lines 421–432.

Verbatim: "by comparing the ℤ_p-ranks of the two modules as in [Lee20, Page-2409], we get that
r = lim_{n→∞} rank_ℤ A(L_n)/p^n and e_n = (rank_ℤ E(L_n) − rank_ℤ E(L_{n−1}))/φ(p^n) − r;
for n ≥ 1".

Translation: the rank comparison gives rank E(L_n) = r p^n + Σ_{m=0}^{n} e_m φ(p^m), where e_m
is the multiplicity of Λ/Φ_m in (8) (finitely many non-zero; rank_ℤp Λ/Φ_m = φ(p^m) and the
Γ_n-coinvariants of Λ^r have rank r p^n). From this the two displayed formulas are claimed.
Deviations from the paper: the rank formula and the finiteness of the multiplicities enter as
hypotheses (they are what "comparing ranks" produces).
-/

open Filter Topology

namespace PaperAudit.C22

def claim : Prop :=
  ∀ (p : ℕ), p.Prime → ∀ (r : ℝ) (e : ℕ → ℝ) (rk : ℕ → ℝ),
    (∃ N, ∀ m, N < m → e m = 0) →
    (∀ n, rk n = r * (p : ℝ) ^ n +
      ∑ m ∈ Finset.range (n + 1), e m * (Nat.totient (p ^ m) : ℝ)) →
    Tendsto (fun n => rk n / (p : ℝ) ^ n) atTop (𝓝 r) ∧
    ∀ n, 1 ≤ n → e n = (rk n - rk (n - 1)) / (Nat.totient (p ^ n) : ℝ) - r

end PaperAudit.C22
