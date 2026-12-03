import Mathlib

/-!
Claim C07 — Proposition 4 (second inequality), §III, paper line 96.

Verbatim: "Proposition 4. \(\chi(G \boxtimes H) \leq \chi(G \lor H) \leq \chi(G)\chi(H)\)."

Translation: χ is `chromaticNumber : ℕ∞`; this file is χ(G∨H) ≤ χ(G)χ(H).
Deviations from the paper: graphs taken finite.
-/

namespace PaperAudit.C07

/-- OR product (l. 78-84): distinct pairs adjacent in some coordinate. -/
def orProd {V W : Type} (G : SimpleGraph V) (H : SimpleGraph W) : SimpleGraph (V × W) :=
  SimpleGraph.fromRel fun a b => G.Adj a.1 b.1 ∨ H.Adj a.2 b.2

def claim : Prop :=
  ∀ (V W : Type) [Fintype V] [Fintype W] (G : SimpleGraph V) (H : SimpleGraph W),
    (orProd G H).chromaticNumber ≤ G.chromaticNumber * H.chromaticNumber

end PaperAudit.C07

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C07.lean): DO NOT EDIT ====

namespace PaperAudit.C07

-- Helper lemmas may go here. Finish with EXACTLY ONE of:
--   theorem proved  : claim   := by ...
--   theorem refuted : ¬ claim := by ...
-- Optional extras, reported but never a substitute for the two above:
--   theorem nonvacuous : <the hypotheses of `claim` are jointly satisfiable> := ...
--   theorem repaired   : <claim with the missing hypothesis added>          := ...

theorem proved : claim := by
  intro V W _ _ G H
  have fin : ∀ {U : Type} [Fintype U] (K : SimpleGraph U), ∃ n : ℕ, K.chromaticNumber = n := by
    intro U _ K
    have := K.chromaticNumber_le_card
    exact ENat.ne_top_iff_exists.mp (ne_top_of_le_ne_top (ENat.natCast_ne_top _) this) |>.imp fun n h => h.symm
  obtain ⟨n, hn⟩ := fin G
  obtain ⟨m, hm⟩ := fin H
  have hGc : G.Colorable n := SimpleGraph.chromaticNumber_le_iff_colorable.mp hn.le
  have hHc : H.Colorable m := SimpleGraph.chromaticNumber_le_iff_colorable.mp hm.le
  obtain ⟨c1⟩ := hGc
  obtain ⟨c2⟩ := hHc
  have hc : (orProd G H).Colorable (n * m) := by
    refine ⟨SimpleGraph.Coloring.mk (fun a => (finProdFinEquiv (c1 a.1, c2 a.2))) ?_⟩
    intro a b hab
    simp only [orProd, SimpleGraph.fromRel_adj] at hab
    intro heq
    have := finProdFinEquiv.injective heq
    obtain ⟨-, (h | h) | (h | h)⟩ := hab
    · exact c1.valid h (congrArg Prod.fst this)
    · exact c2.valid h (congrArg Prod.snd this)
    · exact c1.valid h (congrArg Prod.fst this).symm
    · exact c2.valid h (congrArg Prod.snd this).symm
  rw [hn, hm]
  exact_mod_cast hc.chromaticNumber_le

end PaperAudit.C07
