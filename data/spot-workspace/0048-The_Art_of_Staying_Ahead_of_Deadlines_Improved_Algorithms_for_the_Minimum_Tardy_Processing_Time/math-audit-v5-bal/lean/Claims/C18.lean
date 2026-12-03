import Mathlib

/-!
Claim C18 — key step of the proof of Lemma 4.1, paper lines 80–84.

Verbatim: "for any x ∈ [0..d_max]^m, once x ∈ S̃_j \ S_{j-1}, then x ∈ S_j, …, S_n. Hence,
we have |{ j ∈ [n] | x ∈ S̃_j \ S_{j-1} }| ≤ 1."

Translation: The multi-machine DP display (l. 72) is not printed; it is reconstructed from l. 72–74
("the i-th entry of each vector corresponds to the i-th machine"; "apply our trimming
strategy point-wise, for each of the m (independent) entries"): S_0 = {0},
S̃_j = ⋃_k ((S_{j-1} ∩ {y | y_k + p_j ≤ d_j}) + p_j e_k), S_j = S̃_j ∪ S_{j-1}.
Deviations from the paper: the DP reconstruction above.
-/

namespace PaperAudit.C18

/-- Multi-machine `S̃` (l. 74, trimming point-wise): add the job `(p, d)` to some machine
`k` whose load stays `≤ d`. -/
def mTildeOf (m p d : ℕ) (S : Set (Fin m → ℕ)) : Set (Fin m → ℕ) :=
  {x | ∃ k : Fin m, ∃ y ∈ S, y k + p ≤ d ∧ x = Function.update y k (y k + p)}

/-- Multi-machine sets: `S_0 = {0}`, `S_j = S̃_j ∪ S_{j-1}`. -/
def mS (m : ℕ) (p d : ℕ → ℕ) : ℕ → Set (Fin m → ℕ)
  | 0 => {0}
  | j + 1 => mTildeOf m (p (j + 1)) (d (j + 1)) (mS m p d j) ∪ mS m p d j

/-- `S̃_j` for `j ≥ 1`. -/
def mTildeS (m : ℕ) (p d : ℕ → ℕ) (j : ℕ) : Set (Fin m → ℕ) :=
  mTildeOf m (p j) (d j) (mS m p d (j - 1))

/-- `d_max = max_{j ∈ [n]} d_j`. -/
def dmax (n : ℕ) (d : ℕ → ℕ) : ℕ := (Finset.Icc 1 n).sup d

def claim : Prop :=
  ∀ (m n : ℕ) (p d : ℕ → ℕ) (x : Fin m → ℕ), (∀ k, x k ≤ dmax n d) →
    {j : ℕ | 1 ≤ j ∧ j ≤ n ∧ x ∈ mTildeS m p d j ∧ x ∉ mS m p d (j - 1)}.ncard ≤ 1

end PaperAudit.C18
