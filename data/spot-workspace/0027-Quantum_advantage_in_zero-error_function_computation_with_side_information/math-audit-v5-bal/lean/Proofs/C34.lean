import Mathlib

/-!
Claim C34 — §VI proof of R_quantum(g), paper line 302.

Verbatim: "We have \( C_{5}^{\vee m} = \overline{C_{5}^{\boxtimes m}} = C_{5}^{\boxtimes m} \), and in particular \( C_{5}^{\vee 2} = C_{5}^{\boxtimes 2} \)."

Translation: '=' read as graph isomorphism (`≃g`), since the step rests on C₅ being self-complementary (l. 224); literal equality would already fail at m = 1.
Deviations from the paper: m-fold products are written on `Fin m → V` rather than as iterated binary products (canonically isomorphic); m ≥ 1.
-/

namespace PaperAudit.C34

/-- m-fold strong product G^{⊠m} on m-sequences (l. 76). -/
def strongPow {V : Type} (G : SimpleGraph V) (m : ℕ) : SimpleGraph (Fin m → V) :=
  SimpleGraph.fromRel fun x x' => ∀ i, x i = x' i ∨ G.Adj (x i) (x' i)

/-- m-fold OR product G^{∨m} on m-sequences (l. 86). -/
def orPow {V : Type} (G : SimpleGraph V) (m : ℕ) : SimpleGraph (Fin m → V) :=
  SimpleGraph.fromRel fun x x' => ∃ i, G.Adj (x i) (x' i)

/-- The pentagon C₅. -/
abbrev C5 : SimpleGraph (Fin 5) := SimpleGraph.cycleGraph 5

def claim : Prop :=
  ∀ m : ℕ, 1 ≤ m →
    Nonempty (orPow C5 m ≃g (strongPow C5 m)ᶜ) ∧ Nonempty ((strongPow C5 m)ᶜ ≃g strongPow C5 m)

end PaperAudit.C34

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C34.lean): DO NOT EDIT ====

namespace PaperAudit.C34

-- Helper lemmas may go here. Finish with EXACTLY ONE of:
--   theorem proved  : claim   := by ...
--   theorem refuted : ¬ claim := by ...
-- Optional extras, reported but never a substitute for the two above:
--   theorem nonvacuous : <the hypotheses of `claim` are jointly satisfiable> := ...
--   theorem repaired   : <claim with the missing hypothesis added>          := ...

instance : DecidableRel (strongPow C5 2).Adj := by
  unfold strongPow; infer_instance

lemma deg8 : ∀ w, (strongPow C5 2).degree w = 8 := by decide +kernel

theorem refuted : ¬ claim := by
  intro h
  obtain ⟨f⟩ := (h 2 (by norm_num)).2
  classical
  have hd := f.degree_eq (0 : Fin 2 → Fin 5)
  have h1 : (strongPow C5 2).degree (f 0) = 8 := deg8 _
  have h2 := SimpleGraph.degree_compl (strongPow C5 2) (0 : Fin 2 → Fin 5)
  have h3 : (strongPow C5 2).degree (0 : Fin 2 → Fin 5) = 8 := deg8 _
  simp only [Fintype.card_fun, Fintype.card_fin] at h2
  convert_to False using 0
  omega

end PaperAudit.C34
