import Mathlib

/-!
Claim C17 — Definition 2.2, §2.2, paper lines 219–231.

Verbatim: "U_{k,\gamma} = \sum_{i,j=1,\cdots,2g} \int_{\gamma_i} \phi_{\mathbb{C}}(U_k) \cdot
(\gamma_i \cdot \gamma_j) \cdot \overline{\int_{\gamma_j} \phi_{\mathbb{C}}(U_k)} ... be the
\(k\)-th diagonal entry of the following \(g \times g\) matrix P_X \cdot Q \cdot \overline{P_X}^T"

Translation: P = P_X a g × 2g complex matrix with P k i = ∫_{γ_i} φ_C(U_k); Q the 2g × 2g
intersection matrix (taken arbitrary complex — the identity is purely algebraic); the
conjugate transpose \overline{P_X}^T is `Pᴴ` (`Matrix.conjTranspose`, entrywise `star`).
Indices 0-based (`Fin`).
Deviations from the paper: Q is not restricted to the standard symplectic matrix (a
generalisation; the paper's Q is a special case).
-/

namespace PaperAudit.C17

def claim : Prop :=
  ∀ (g : ℕ) (P : Matrix (Fin g) (Fin (2 * g)) ℂ) (Q : Matrix (Fin (2 * g)) (Fin (2 * g)) ℂ)
    (k : Fin g),
    ∑ i, ∑ j, P k i * Q i j * star (P k j) = (P * Q * P.conjTranspose) k k

end PaperAudit.C17
