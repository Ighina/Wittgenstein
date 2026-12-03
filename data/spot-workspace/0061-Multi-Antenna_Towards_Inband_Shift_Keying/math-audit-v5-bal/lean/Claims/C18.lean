import Mathlib

/-!
Claim C18 — §III-A, paper lines 113–119.

Verbatim: "We can optimize the spectral shape without influencing the performance, e.g., error
and information rate, of a digital communication system. In discrete time, a phase shift by φ and
by φ + 2π cannot be distinguished. … Consider the general set of PSK phase shifts
𝒫(ω) = {0, 2π/M − 2πω₁, …, 2π(M − 1)/M − 2πω_{M−1}}, for some binary vector
ω = [ω₁, …, ω_{M−1}] ∈ {0,1}^{M−1}."

Translation: a discrete-time symbol with phase shift θ is the unit complex number exp(iθ). The
claim: for every M ≥ 1 and every binary ω, each phase shift of 𝒫(ω) gives the same discrete-time
symbol as the corresponding element of 𝒫: exp(i(2πk/M − 2πω_k)) = exp(i·2πk/M) for k : Fin M.
ω is rendered `Fin M → Bool` (ω_k = 1 iff `ω k = true`); the paper has no ω₀ (its first element
is 0), and quantifying over ω₀ as well only adds the case 0 − 2π, which is no stronger.
Deviations from the paper: "cannot be distinguished" rendered as equality of exp(iθ); the
performance consequence (error/information rate unchanged) follows because the discrete-time
signal is identical and is not separately formalised.
-/

namespace PaperAudit.C18

def claim : Prop :=
  ∀ (M : ℕ), 0 < M → ∀ (ω : Fin M → Bool) (k : Fin M),
    Complex.exp (Complex.I *
        ((2 * Real.pi * (k : ℝ) / M - 2 * Real.pi * (if ω k then 1 else 0) : ℝ) : ℂ))
      = Complex.exp (Complex.I * ((2 * Real.pi * (k : ℝ) / M : ℝ) : ℂ))

end PaperAudit.C18
