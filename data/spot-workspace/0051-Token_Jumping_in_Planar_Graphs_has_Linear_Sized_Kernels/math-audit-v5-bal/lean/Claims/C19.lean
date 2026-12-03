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
