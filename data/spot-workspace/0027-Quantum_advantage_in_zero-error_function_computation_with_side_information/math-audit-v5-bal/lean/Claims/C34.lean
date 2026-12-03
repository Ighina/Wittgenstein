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
