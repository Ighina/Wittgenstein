import Mathlib

/-!
Claim C08 — implicit positivity of the index of K in §2.3, paper lines 190–192 (with 163, 473).

Verbatim (l. 190): "M[a, b] is equal to the image of the \( q^{p_a} K^{(i_a)}_{\frac{p_a-p_b}{2}} \)
under the map \(\Phi\), where \( K^{(i)}_k \) is the kernel of the following map:
\( I_i(\infty) \xrightarrow{\epsilon^k_i} q^{-2k} I_i(\infty) \to 0 \)"
Verbatim (l. 473): "For each \( i \in I \) and \( k \in \mathbb{Z}_{>0} \), we define the graded
\( \tilde{\Pi} \)-module \( K_k^{(i)} \)".
Verbatim (l. 163, admissibility (1)): "$p_{s^+} = p_s + 2$".

Implicit claim: for an i-box [a,b] (l. 180: a ≤ b, i_a = i_b) with a < b, the index
k = (p_a − p_b)/2 at which K^{(i_a)}_k is used is a positive integer, as the definition of K_k
(k ∈ ℤ_{>0}) requires.

Translation: the colour sequence is `i : ℤ → ι`, the heights `p : ℤ → ℤ`. Admissibility (1)
p_{s^+} = p_s + 2, where s^+ = min {t > s | i_t = i_s} (l. 132), is the hypothesis: whenever
t > s has the same colour and no index strictly between has that colour, p t = p s + 2.
`(p a - p b) / 2` is integer division; for an i-box p_b − p_a is even, so it is exact.
Deviations from the paper: admissibility conditions (2) and (3) (l. 164–165) are not imposed.
They play no role in the arithmetic of p along one colour; any refuting instance should be
checked against them (e.g. type A₁, where i is constant, (2) is vacuous and (3) holds with
w₀ = s₁, l = 1).
-/

namespace PaperAudit.C08

def claim : Prop :=
  ∀ (ι : Type) (i : ℤ → ι) (p : ℤ → ℤ),
    (∀ s t : ℤ, s < t → i t = i s → (∀ u : ℤ, s < u → u < t → i u ≠ i s) → p t = p s + 2) →
    ∀ a b : ℤ, a < b → i a = i b → 0 < (p a - p b) / 2

end PaperAudit.C08

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C08.lean): DO NOT EDIT ====

namespace PaperAudit.C08

theorem refuted : ¬ claim := by
  intro h
  have := h Unit (fun _ => ()) (fun s => 2 * s) (by
    intro s t hst _ hu
    by_contra hne
    have : t = s + 1 ∨ s + 1 < t := by omega
    rcases this with h1 | h1
    · apply hne; subst h1; ring
    · exact hu (s+1) (by omega) (by omega) rfl) 0 1 (by norm_num) rfl
  norm_num at this

end PaperAudit.C08
