import Mathlib

/-!
Claim C32 — Lemma 4.2, §4.2, paper line 226 (clusters defined l. 218).

Verbatim: "Lemma 4.2. For all r ∈ [t], i ∈ [k-1], and w_1, w_2 ∈ A^r_i with w_1 ≠ w_2,
C^r(w_1) ∩ C^r(w_2) = ∅."  with  "C^r(w) = {u ∈ V | d(w, u) < d(u, A^r_i - {w})}" (l. 218) and
"d(v, S) = min_{u∈S} d(v, u)" (l. 214).

Translation: the vertex set is an arbitrary type `V`, the shortest-path distance an arbitrary
real function `d` that is symmetric (G is undirected, l. 4). The set A^r_i is a `Finset V`.
`d(u, A − {w}) = min_{a ∈ A−{w}} d(u, a)` (with min ∅ = ∞, so the condition is vacuous when
A = {w}), hence u ∈ C(w) iff d(w,u) < d(u,a) for every a ∈ A with a ≠ w.
Deviations from the paper: symmetry of d is made explicit (undirected graph, l. 4).
-/

namespace PaperAudit.C32

/-- The cluster `C(w) = {u | d(w,u) < d(u, A − {w})}`. -/
def cluster {V : Type} (d : V → V → ℝ) (A : Finset V) (w : V) : Set V :=
  {u | ∀ a ∈ A, a ≠ w → d w u < d u a}

def claim : Prop :=
  ∀ (V : Type) (d : V → V → ℝ), (∀ x y, d x y = d y x) →
    ∀ (A : Finset V) (w₁ w₂ : V), w₁ ∈ A → w₂ ∈ A → w₁ ≠ w₂ →
      cluster d A w₁ ∩ cluster d A w₂ = ∅

end PaperAudit.C32
