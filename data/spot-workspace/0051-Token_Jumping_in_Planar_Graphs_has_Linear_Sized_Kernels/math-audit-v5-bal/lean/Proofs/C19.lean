import Mathlib

/-!
Claim C19 — proof of Claim 4, paper line 72.

Verbatim: "Claims 1 and 2 give \( |V(G)| = |X| + |C_1| + |C_2| + |C_3| \leq 2k + 4k + 26k + 8k
= 40k \)."

Translation: X = I_s ∪ I_t (l. 11). The X-projection class C_Y is taken over the vertices outside
X, C_Y = {v ∈ V(G) \ X : N(v) ∩ X = Y}; C_1, C_2, C_3 are the unions of C_Y over Y ⊆ X with
|Y| ≤ 1, = 2, ≥ 3 (l. 13–16). The claim is (i) the vertex count |V(G)| = |X| + |C_1| + |C_2| + |C_3|
and (ii) given |C_1| < 4k (l. 25), |C_2| ≤ 26k (l. 63–68) and |C_3| ≤ 8k (Claim 2, l. 27),
|V(G)| ≤ 40k.
Deviations from the paper: C_Y is restricted to V(G) \ X. Line 11 literally ranges v over all of
V(G); with that literal reading the classes already partition V(G) and the equality in (i) would
count X twice. The equality written on l. 72 (and the auxiliary vertices v_Y ∉ X used in Claim 2,
l. 29) shows the paper means C_Y ⊆ V(G) \ X; this is the reading adopted. Independence of I_s, I_t
is not needed and is omitted (weaker hypotheses).
-/

namespace PaperAudit.C19

/-- `C_Y` (paper l. 11), over the vertices outside `X`. -/
def projClass {V : Type} [Fintype V] [DecidableEq V] (G : SimpleGraph V) [DecidableRel G.Adj]
    (X Y : Finset V) : Finset V :=
  (Finset.univ \ X).filter (fun v => X.filter (fun x => G.Adj v x) = Y)

/-- `C_1`, `C_2`, `C_3` (paper l. 13–16): union of `C_Y` over `Y ⊆ X` with `|Y|` satisfying `p`. -/
def classUnion {V : Type} [Fintype V] [DecidableEq V] (G : SimpleGraph V) [DecidableRel G.Adj]
    (X : Finset V) (p : ℕ → Prop) [DecidablePred p] : Finset V :=
  (X.powerset.filter (fun Y => p Y.card)).biUnion (fun Y => projClass G X Y)

def claim : Prop :=
  ∀ {V : Type} [Fintype V] [DecidableEq V] (G : SimpleGraph V) [DecidableRel G.Adj]
    (Is It : Finset V) (k : ℕ), Is.card = k → It.card = k →
    let X := Is ∪ It
    let C₁ := classUnion G X (fun n => n ≤ 1)
    let C₂ := classUnion G X (fun n => n = 2)
    let C₃ := classUnion G X (fun n => 3 ≤ n)
    Fintype.card V = X.card + C₁.card + C₂.card + C₃.card ∧
    (C₁.card < 4 * k → C₂.card ≤ 26 * k → C₃.card ≤ 8 * k → Fintype.card V ≤ 40 * k)

end PaperAudit.C19

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C19.lean): DO NOT EDIT ====

namespace PaperAudit.C19

-- Helper lemmas may go here. Finish with EXACTLY ONE of:
--   theorem proved  : claim   := by ...
--   theorem refuted : ¬ claim := by ...
-- Optional extras, reported but never a substitute for the two above:
--   theorem nonvacuous : <the hypotheses of `claim` are jointly satisfiable> := ...
--   theorem repaired   : <claim with the missing hypothesis added>          := ...

theorem proved : claim := by
  intro V _ _ G _ Is It k _ _ X C₁ C₂ C₃
  have hdisj : ∀ (p : ℕ → Prop) [DecidablePred p],
      (classUnion G X p).card =
        ∑ Y ∈ X.powerset, if p Y.card then (projClass G X Y).card else 0 := by
    intro p _
    unfold classUnion
    rw [Finset.card_biUnion, Finset.sum_filter]
    intro a _ b _ hab
    show Disjoint (projClass G X a) (projClass G X b)
    rw [Finset.disjoint_left]
    intro v hv hv'
    simp only [projClass, Finset.mem_filter] at hv hv'
    exact hab (hv.2.symm.trans hv'.2)
  have hfib : (Finset.univ \ X).card = ∑ Y ∈ X.powerset, (projClass G X Y).card := by
    rw [Finset.card_eq_sum_card_fiberwise (f := fun v => X.filter (fun x => G.Adj v x))
      (t := X.powerset)]
    · rfl
    · intro v _
      rw [Finset.mem_coe, Finset.mem_powerset]
      exact Finset.filter_subset _ _
  have hsum : (Finset.univ \ X).card = C₁.card + C₂.card + C₃.card := by
    show _ = (classUnion G X _).card + (classUnion G X _).card + (classUnion G X _).card
    rw [hdisj, hdisj, hdisj, hfib, ← Finset.sum_add_distrib, ← Finset.sum_add_distrib]
    apply Finset.sum_congr rfl
    intro Y _
    by_cases h1 : Y.card ≤ 1
    · have e2 : ¬ Y.card = 2 := by omega
      have e3 : ¬ 3 ≤ Y.card := by omega
      simp [h1, e2, e3]
    · by_cases h2 : Y.card = 2
      · simp [h2]
      · have : 3 ≤ Y.card := by omega
        simp [h1, h2, this]
  have hsd : (Finset.univ \ X).card = Fintype.card V - X.card := by
    rw [Finset.card_sdiff_of_subset (Finset.subset_univ X)]
    simp
  have hXle : X.card ≤ Fintype.card V := by
    simpa using Finset.card_le_univ X
  have hX2 : X.card ≤ 2 * k := by
    have := Finset.card_union_le Is It
    show (Is ∪ It).card ≤ _
    omega
  refine ⟨by omega, fun a b c => by omega⟩

end PaperAudit.C19
