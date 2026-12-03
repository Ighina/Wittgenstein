import Mathlib

/-!
Claim C05 — Lawler–Moore DP correctness, §2, paper lines 21–25.

Verbatim: "one recursively defines the sets S0, . . . , Sn ⊆ [0..P] as in the following: …
The optimal value can be then read off as max S_n." (with l. 19: the problem is to compute
J* ⊆ [n] maximising ∑_{j∈J*} p_j subject to ∑_{i∈J*:i≤j} p_i ≤ d_j for all j ∈ J*).

Translation: S_n is exactly the set of totals of index-order-feasible subsets, which is
what "the optimal value can be read off as max S_n" rests on.
The DP equations (3a)–(3c) are referenced but not printed in the manuscript; they are
reconstructed from l. 29 ("we anyway trim the current set S_j + {0, p_j} by its processing
times greater than d_j") with the standard initialisation S_0 = {0}. Jobs are indexed 1..n,
`p d : ℕ → ℕ` (values at indices outside 1..n are irrelevant).
Deviations from the paper: DP reconstructed (above); "for all j ∈ J" (l. 19) read as J*;
jobs sorted by deadline, d_1 ≤ … ≤ d_n, made explicit (EDF order, standing assumption l. 19).
-/

namespace PaperAudit.C05

/-- One Lawler–Moore step (Eq. 3b–3c): `(S + {0, p}) ∩ [0..d]`. -/
def lmStep (p d : ℕ) (S : Set ℕ) : Set ℕ :=
  {x | (x ∈ S ∨ ∃ y ∈ S, x = y + p) ∧ x ≤ d}

/-- Lawler–Moore sets `S_0 = {0}`, `S_j = (S_{j-1} + {0, p_j}) ∩ [0..d_j]`; jobs are `1..n`. -/
def lmS (p d : ℕ → ℕ) : ℕ → Set ℕ
  | 0 => {0}
  | j + 1 => lmStep (p (j + 1)) (d (j + 1)) (lmS p d j)

def claim : Prop :=
  ∀ (n : ℕ) (p d : ℕ → ℕ),
    (∀ i k, 1 ≤ i → i ≤ k → k ≤ n → d i ≤ d k) →
    lmS p d n =
      {t | ∃ J : Finset ℕ, J ⊆ Finset.Icc 1 n ∧
        (∀ j ∈ J, ∑ i ∈ J.filter (· ≤ j), p i ≤ d j) ∧ t = ∑ j ∈ J, p j}

end PaperAudit.C05
