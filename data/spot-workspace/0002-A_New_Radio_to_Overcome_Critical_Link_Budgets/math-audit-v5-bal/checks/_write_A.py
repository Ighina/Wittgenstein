import json, os
base = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
paper = open(os.path.join(base, "..", "paper.md"), encoding="utf-8").read()
q7 = r"For \( T = N \), the same combining gain as with transmit beamforming is achieved."
assert q7 in paper
C = "checks/C05_C06_eq4_unitary.py"


def nd(cid, conf, restate, attack, steps, ledger, cross, hint, note, alts=None, evidence=""):
    return {"claim_id": cid, "outcome": "NO_DEFECT_FOUND", "error_detected": False, "confidence": conf,
            "severity": None, "category": None, "defect_location": None, "exact_quote": None,
            "evidence": evidence, "missing_hypothesis": None, "stated_elsewhere": None,
            "counterexample": None, "checks": [C],
            "passes": {"restate": restate, "attack": attack, "proof_steps": steps,
                       "hypothesis_ledger": ledger, "cross_statement": cross},
            "alternate_readings": alts or [], "prover_hint": hint, "prover_note": note,
            "new_claim_suggested": None}


R = []
R.append(nd("C01", 0.9, "For phi in C^{Nx1}, x_b in C^{1xN}, rank(phi x_b) = 1.",
 "Degenerate phi=0 or x_b=0 gives rank 0; but phi holds phase shifts (unit modulus, l.43) and x_b PSK symbols, so both are nonzero in context. Numeric rank = 1 for all tested N.",
 "No proof; outer product of nonzero vectors has rank 1: OK.",
 "phi != 0, x_b != 0 implicit (phase-shift vector, data symbols).", "Consistent with eq.(2).",
 "prove", "Rank of vecMulVec u v is 1 for u != 0, v != 0; add phi != 0, x != 0 (implied by 'phase shifts').",
 ["phi, x_b arbitrary: false when either is zero (uncharitable)", "phi of phases (nonzero): true"],
 "Script: rank 1 for (N,T) = (1,1),(2,2),(2,5),(4,4),(3,7)."))
R.append(nd("C02", 0.7, "Coherent combining of the N^2 entries of phi x_b onto N symbols yields an N-fold gain in received power (vs. a single antenna at equal total transmit power, equal |h_n|, phi matched).",
 "With ||phi||^2 = P, |h_n| = 1, phi = sqrt(P/N) conj(h): |h phi|^2 = N P, i.e. N-fold over a single antenna of power P (checks/C07_gain_compare.py: SNR_BF = N). Under per-antenna normalisation the gain vs. one antenna is N^2, so 'can result in an N-fold gain' is true under total-power normalisation and a lower bound otherwise.",
 "Heuristic 'N entries per symbol -> N-fold': OK under total-power normalisation.",
 "Implicit equal |h_n| and total-power constraint; not stated.",
 "Its baseline (equal total power, coherent in-air superposition) differs from the one used for the T-fold claim of C07; the defect is reported on C07.",
 "unclear", "Formalise as |sum_n h_n conj(h_n)|^2 / ||h||^2 = ||h||^2 = N for |h_n| = 1 (array gain N).",
 ["total-power normalisation: N-fold, true", "per-antenna normalisation: N^2-fold, 'can result in N-fold' still true"]))
R.append(nd("C03", 0.95, "h (phi x_b) = (h phi) x_b.", "Associativity; no degenerate failure.",
 "OK (Matrix.mul_assoc).", "none", "Consistent with eq.(1).", "prove", "Matrix.mul_assoc."))
R.append(nd("C04", 0.85, "Under a transmit-power constraint ||phi|| = ||h||, |h phi| <= ||h||^2 with equality at phi = h^dagger.",
 "Without a power constraint 'optimal' is meaningless (scale phi up). With ||phi|| fixed, Cauchy-Schwarz gives the optimum phi proportional to h^dagger; h^dagger itself is optimal for ||phi|| = ||h|| and optimal up to scaling in general. The phase-only remark (l.52) is consistent: optimum reachable with phases only iff all |h_n| are equal.",
 "No proof; appeal to matched-filter theory = Cauchy-Schwarz: OK.", "Power constraint implicit.",
 "Matches C03's received signal h phi x_b.",
 "prove", "Cauchy-Schwarz in C^N (abs inner <= norm*norm) plus equality at phi = conj(h).",
 ["optimal up to positive scaling under a power constraint: true", "optimal among all phi with no constraint: false (unbounded) - uncharitable"]))
R.append(nd("C05", 0.95, "For N <= T, diag(x_b) the NxT matrix, F_b TxT with n-th row f_{b,n}: h diag(x_b) F_b = sum_{n<N} h_n x_{b,n} f_{b,n}.",
 "Numerical check for (N,T) in {(1,1),(2,2),(2,5),(4,4),(3,7)}: max error <= 2.3e-16. N > T would leave rows n >= T undefined; the paper's instances have T >= N (T = N, or T = 46 > 32).",
 "Expansion of the product: OK.", "N <= T implicit (row f_{b,n}, n < N, must exist and the NxT diagonal must have N entries).",
 "Consistent with eq.(3).", "prove", "Expand vecMul; diag entry (i,j) = x_i if i = j; needs N <= T (Fin.castLE).", [],
 "Script output: eq4 err ~1e-16 for all tested (N,T)."))
R.append(nd("C06", 0.8, "If F_b is unitary (orthonormal rows) and N <= T, then (h T_b) f_{b,m}^dagger = h_m x_{b,m} for every m < N: no crosstalk.",
 "Random unitary F, (N,T) up to (3,7): crosstalk error <= 9.4e-16. Crosstalk-freeness holds for any scalar multiple of a unitary matrix as well. The trailing clause 'that provide the T-fold improvement of SINR' is not true for a literally unitary F_b (unit-norm rows give post-MF SNR |h_m|^2/sigma^2, no T-fold gain); it needs F_b = sqrt(T) x unitary (unit-modulus entries, as for the DFT of eq.(7)). Under the charitable reading 'unitary up to scaling' both parts hold; normalisation looseness, not reported as a defect here (the gain comparison is reported on C07).",
 "Orthonormal rows: f_n f_m^dagger = delta_{nm}: OK.", "F_b unitary (stated); N <= T implicit.",
 "Gain clause interacts with C07.",
 "prove", "sum_n h_n x_n <f_n, f_m> = h_m x_m from F F^H = I.",
 ["F_b literally unitary: crosstalk-free true, T-fold SINR false", "F_b / sqrt(T) unitary: both true"],
 "Script output: MF crosstalk err <= 9.4e-16 for all tested (N,T)."))
R.append({
 "claim_id": "C07", "outcome": "PROOF_DEFECT", "error_detected": True, "confidence": 0.7, "severity": "critical",
 "category": "Invalid inference", "defect_location": "Sec. III.A, paragraph after eq.(3) (l.60)", "exact_quote": q7,
 "evidence": (
  "The T-fold gain of $T_b=\\mathrm{diag}(x_b)F_b$ and the N-fold gain of beamforming (C02) are measured against different baselines, so 'for $T=N$ the same combining gain' does not follow. "
  "In beamforming the N copies of each symbol superimpose coherently in the air **before** the noise (received amplitude $\\sum_n|h_n||\\phi_n|$); in $\\mathrm{diag}(x_b)F_b$ the T samples of a symbol are combined **after** the noise by the matched filter. "
  "Under any common normalisation the per-symbol SNR differs by a factor N: with total transmit power P per slot, $|h_n|=1$, $T=N$ (equal rate), beamforming gives $|h\\phi|^2/\\sigma^2=NP/\\sigma^2$, while the matched filter $f_{b,m}^\\dagger/\\sqrt T$ applied to $\\sum_n h_n x_{b,n}\\sqrt{P/N}f_{b,n}$ gives $T(P/N)/\\sigma^2=P/\\sigma^2$. "
  "With per-antenna power instead, beamforming gives $N^2$ and diag(x)F gives $T=N$. "
  "checks/C07_gain_compare.py: N=T=2,4,8,16 -> SNR_BF = 2,4,8,16; SNR_TISK = 1.000 (MF noise var 0.99-1.00); ratio BF/TISK = N. "
  "The count 'TN entries / N symbols = T' vs 'N^2 entries / N symbols = N' is an energy count that ignores the coherent amplitude superposition only beamforming obtains. "
  "The same comparison underlies the abstract's 'no loss in link budget gain compared to spatial beamforming at the transmitter'."),
 "missing_hypothesis": None, "stated_elsewhere": None,
 "counterexample": "N=T=4, |h_n|=1, total transmit power 1 per slot, sigma^2=1: beamforming per-symbol SNR 4; diag(x)F with unit-modulus DFT rows and matched filter: SNR 1.",
 "checks": ["checks/C07_gain_compare.py"],
 "passes": {
  "restate": "Under mild conditions on F_b, diag(x_b)F_b gives a T-fold improvement of received power/SINR; for T=N this equals the combining gain of transmit beamforming (C02, N-fold).",
  "attack": "Equal-rate (T=N), equal-power comparison with |h_n|=1: beamforming SNR exceeds diag(x)F SNR by factor N under both total-power and per-antenna normalisations (script).",
  "proof_steps": "(i) TN entries onto N symbols -> T-fold: OK only vs. one sample at the same per-antenna amplitude (energy count). (ii) N^2 entries onto N symbols -> N-fold (C02): OK vs. equal total power. (iii) T=N => same gain: WRONG, (i) and (ii) use different references; coherent in-air superposition gives beamforming an extra factor N.",
  "hypothesis_ledger": "'Mild conditions' never stated; unit-modulus rows (||f_n||^2 = T) are needed for the T-fold claim, conflicting with the literal 'unitary' of l.68. Equal |h_n| implicit.",
  "cross_statement": "Inconsistent normalisation with C02; with C06's literal 'unitary' (unit-norm rows) there is no T-fold gain at all."},
 "alternate_readings": [
  "'combining gain' = number of transmitted entries per symbol (pure counting): T and N, equal for T=N - true, but the text asserts a gain in received power / SINR",
  "received SNR per symbol at equal transmit power and equal rate: false by a factor N"],
 "prover_hint": "refute",
 "prover_note": "Model per-symbol SNR: BF = |sum_n |h_n| sqrt(P/N)|^2 = N P vs MF = T P/N = P at T=N, |h_n|=1; N=2 is a witness.",
 "new_claim_suggested": None})
R.append(nd("C08", 0.92, "If |x_{b,n}| = 1 and f_{b,n} is a DFT row with entries exp(2 pi j t n / T), every entry x_{b,n} f_{b,n,t} of t_n has modulus 1.",
 "Product of unit-modulus numbers; also constant envelope (modulus 1/sqrt T) for the normalised DFT. Script: envelope min = max = 1 for all tested (N,T).",
 "OK (|ab| = |a||b|).", "x on the unit circle (stated).", "Consistent with eqs. (5), (7).",
 "prove", "abs_mul and |exp(i theta)| = 1.", [], "Script: env range [1.0, 1.0]."))
json.dump({"reviews": R}, open(os.path.join(base, "audit", "adversary_A.json"), "w", encoding="utf-8"),
          ensure_ascii=False, indent=1)
print("ok", len(R))
