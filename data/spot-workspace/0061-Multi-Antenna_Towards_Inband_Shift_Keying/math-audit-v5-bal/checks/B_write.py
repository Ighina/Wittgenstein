import json, os
AD = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def R(cid, outcome, conf, evidence, passes, hint, note, checks=(), alt=(), stated=None, ce=None):
    return {"claim_id": cid, "outcome": outcome, "error_detected": False, "confidence": conf,
            "severity": None, "category": None, "defect_location": None, "exact_quote": None,
            "evidence": evidence, "missing_hypothesis": None, "stated_elsewhere": stated,
            "counterexample": ce, "checks": list(checks), "passes": passes,
            "alternate_readings": list(alt), "prover_hint": hint, "prover_note": note,
            "new_claim_suggested": None}


rv = []
rv.append(R("C13", "CANNOT_REVIEW", 0.55,
 "Bare appeal to Proakis [6]; 'most efficient frequency modulation' has no defined criterion in the paper (spectral efficiency? minimum modulation index $h=1/2$ for orthogonal CPFSK?). Under the standard reading (MSK has the minimum tone separation $h=1/2$ giving orthogonal binary CPFSK, with a compact spectrum) the citation is a fair textbook statement. The follow-up claims ('not proven optimal' with differential precoding; 'certainly not optimal' when linearisable at BT=0.3) are opinions supported only by the QMSK argument of l. 81; nothing concrete to refute.",
 {"restate": "MSK is the most efficient FM [6]; with differential precoding MSK is not proven optimal; at BT=0.3 GMSK ~ linear modulation and is then not optimal.",
  "attack": "No defined optimality criterion, so no instance can contradict it.",
  "proof_steps": "citation only",
  "hypothesis_ledger": "none stated",
  "cross_statement": "Consistent with l. 81 (QMSK argued more spectrally efficient), offered as the reason MSK is not optimal."},
 "unclear", "Not formalisable: optimality notion undefined; treat as citation.",
 alt=["efficiency = minimum orthogonal tone spacing (h=1/2): true, standard",
      "efficiency = bits/s/Hz over all FM schemes: not a theorem in [6]; overstated but not checkable"]))

rv.append(R("C14", "NO_DEFECT_FOUND", 0.92,
 "`checks/C14_C15_arith.py`: `max |shift| = 3*pi/4 ratio to pi/2 = 3/2`. The phase-shift set $\\{\\pm\\pi/4,\\pm3\\pi/4\\}$ has maximum modulus $3\\pi/4$ vs $\\pi/2$ for binary MSK. 'Frequency deviation' is expressed in phase-per-symbol units, consistent with $f=\\dot\\varphi/2\\pi$. The '37% wider' spectrum is read off Fig. 2 (not checkable here); it is not in tension with the 1.5 ratio, since the occupied bandwidth of Gaussian-filtered CPM is not proportional to peak deviation.",
 {"restate": "max{|x| : x in {+-pi/4, +-3pi/4}} = 3pi/4 (> pi/2).",
  "attack": "computed; correct.",
  "proof_steps": "max of finite set: OK",
  "hypothesis_ledger": "set as stated l. 81",
  "cross_statement": "Gray mapping of 4 shifts consistent; rate doubling (C15) consistent with 2 bits/symbol."},
 "prove", "Finite max over 4 reals; norm_num with pi > 0.", checks=["checks/C14_C15_arith.py"]))

rv.append(R("C15", "NO_DEFECT_FOUND", 0.72,
 "`checks/C14_C15_arith.py`: `2/1.37 = 200/137 1.4598540145985401 gain% = 45.98540145985402 >=46%? False`. Spectral-efficiency ratio = (rate ratio 2)/(bandwidth ratio <= 1.37) >= 200/137 ~ 1.4599, i.e. a gain of at least 45.99%. 'At least 46%' therefore holds only to rounding (0.015 percentage points short if 37% is exact; true if the real widening is <= 36.98%, and 37% is itself a rounded figure read off Fig. 2). The direction of the bound is right (upper bound on width gives lower bound on efficiency). Not a substantive error.",
 {"restate": "If width ratio w <= 1.37 and rate ratio = 2, then efficiency ratio 2/w >= 1.46.",
  "attack": "boundary w = 1.37 gives 1.45985 < 1.46 (rounding only).",
  "proof_steps": "2/w >= 2/1.37: OK; 2/1.37 >= 1.46: off by rounding (1.4599)",
  "hypothesis_ledger": "w <= 1.37 from Fig. 2; rate doubling from QPSK vs binary",
  "cross_statement": "depends on C14 (no defect)."},
 "unclear", "Literal 2/1.37 >= 1.46 is false (200/137 < 146/100); with rounding tolerance (e.g. >= 1.455) it is norm_num.",
 checks=["checks/C14_C15_arith.py"],
 alt=["exact reading: 2/1.37 - 1 >= 0.46 -- false by 0.00015",
      "rounded reading: gain ~ 46% to the stated precision -- true"]))

rv.append(R("C16", "CANNOT_REVIEW", 0.7,
 "Citation to Ekanayake [8]. Standard fact: MSK/QMSK can be viewed as offset-QAM-type signalling where the I and Q branches carry independent bit streams; with Gray mapping each quadrature bit is detected separately. Plausible and not contradicted elsewhere in the paper; with Gaussian filtering the independence is approximate, but the claim is attributed to [8].",
 {"restate": "In QMSK with Gray mapping the two quadrature components are separately demodulable.",
  "attack": "none concrete; Gaussian filtering adds only approximate cross-ISI.",
  "proof_steps": "citation only",
  "hypothesis_ledger": "Gray mapping (stated)",
  "cross_statement": "consistent with l. 81 rate doubling."},
 "unclear", "Citation; not formalisable from the paper."))

rv.append(R("C17", "NO_DEFECT_FOUND", 0.93,
 "`checks/C17_C18_phaseshift.py` for M = 1..8: every difference of two regular M-PSK phases $2\\pi b/M-2\\pi a/M$ reduced mod $2\\pi$ lies in $\\mathcal P=\\{2\\pi j/M\\}_{j=0}^{M-1}$ (`diff-in-P True` for every M), and the map is onto (j = b-a mod M). A repeated symbol gives difference 0, so no phase shift and constant instantaneous frequency. The mod-2pi identification is the paper's own discrete-time convention (l. 113).",
 {"restate": "for all a b in ZMod M: 2pi b/M - 2pi a/M == 2pi((b-a) mod M)/M (mod 2pi); a=b gives 0.",
  "attack": "M=1..8 exhaustive, including degenerate M=1.",
  "proof_steps": "residue difference: OK",
  "hypothesis_ledger": "regular PSK; mod-2pi (l. 113)",
  "cross_statement": "Consistent with Sec. II (phi_u(0)=phi_l(0)=0 is the repeated shift) and with C18, where the first element 0 of P(omega) is never shifted."},
 "prove", "b-a = j + M q with j = (b-a) mod M, so the difference is 2pi j/M + 2pi q.",
 checks=["checks/C17_C18_phaseshift.py"]))

rv.append(R("C18", "NO_DEFECT_FOUND", 0.93,
 "`checks/C17_C18_phaseshift.py`: for M=1..8 and every omega in {0,1}^{M-1}, $e^{i(2\\pi k/M-2\\pi\\omega_k)}=e^{i2\\pi k/M}$ (`omega-invariant True`). All-zero omega gives shifts in [0, 2pi(M-1)/M] (subset of [0,2pi)); all-one omega gives {0} together with [-2pi(M-1)/M, -2pi/M] (subset of (-2pi,0]). 'For the latter case [phi+2pi] the instantaneous frequency is larger than for the former' is correct: a larger phase increment over the same pulse means a larger frequency integral. Error/information-rate invariance holds because the discrete-time symbol set is identical.",
 {"restate": "for all M, omega, k: exp(i(2pi k/M - 2pi omega_k)) = exp(i 2pi k/M).",
  "attack": "exhaustive small M; M=1 (empty omega) trivial.",
  "proof_steps": "2pi-periodicity of exp(i.): OK",
  "hypothesis_ledger": "omega binary (any integer vector would do)",
  "cross_statement": "consistent with C17 and with l. 73/91 (2pi multiples matter only in continuous time)."},
 "prove", "Complex.exp_sub plus exp(2 pi i n) = 1 for integer n (Complex.exp_int_mul_two_pi_mul_I).",
 checks=["checks/C17_C18_phaseshift.py"]))

rv.append(R("C19", "NO_DEFECT_FOUND", 0.65,
 "Direction check: all-zero omega gives phase shifts in [0,2pi), so frequency deviations go only upward, i.e. toward the band centre for the leftmost subcarrier; all-one omega gives shifts in (-2pi,0], deviations only downward, toward the centre for the rightmost subcarrier (ranges verified in `checks/C17_C18_phaseshift.py`). This agrees with Sec. II (upper sideband phi_u in {0,-pi}, lower sideband phi_l in {0,pi}) and with l. 159 (centre carrier uses -pi). Not swapped. 'Optimal' is undefined (l. 123 concedes the criterion is open), so the optimality is heuristic; under the paper's own heuristic (minimise the maximal deviation from band centre) all-zero/all-one are optimal at the edges provided an excursion of up to 2pi(M-1)/M per symbol does not cross the band centre, which is what 'if the number of subcarriers is large' secures. No checkable defect.",
 {"restate": "For the leftmost subcarrier the optimal omega is 0; for the rightmost it is the all-one vector.",
  "attack": "tested for a swapped direction: consistent with sign conventions of eq. (4) and l. 159.",
  "proof_steps": "heuristic; GAP (optimality not proven, criterion undefined)",
  "hypothesis_ledger": "'N large' used implicitly so deviations stay in band",
  "cross_statement": "consistent with C18, eq. (4), l. 159"},
 "unclear", "Formalisable only under the l. 123 min-max-deviation criterion; then a sign argument.",
 checks=["checks/C17_C18_phaseshift.py"]))

rv.append(R("C20", "NO_DEFECT_FOUND", 0.7,
 "Charitable reading (frequency pulse length L chips <= T-N, subcarriers on N-point DFT bins with spacing $1/(N T_{chip})$): in the last N chips of each symbol every subcarrier is a pure tone $e^{i(2\\pi nk/N+\\theta_n)}$ and the FFT separates them exactly. `checks/C20_fft_orth.py` (N=8, causal pulse spreading the shift over L chips): T=10, L=2 or 3 gives `|X| = [8. 8. 8. 8. 8. 8. 8. 8.]` (perfect separation); T=10, L=5 gives `[ 8.029  8.    10.882  7.127 10.397 ...]` and T=8=N, L=3 gives `[ 2.018  3.569  5.537 ...]` (crosstalk). So 'T > N' alone does not make the pulse decay; the claim needs L <= T-N (+1 with this sampling convention). The paper states this caveat itself right afterwards ('The frequency pulse may not have fully decayed ... some crosstalk may remain', l. 139) and Sec. IV says 'largely decayed', so this is not a MISSING_HYPOTHESIS finding. Side note for the orchestrator (outside this claim): in the Sec. IV example the chip is 800/70 = 11.43 ns and the spacing 1/(64 x 11.43 ns) = 1.367 MHz (matches '1.37 MHz'), but the 91.4 ns pulse spans 8.0 chips > T-N = 6, so decay there is only partial, consistent with the finite SIR of 34.4 dB.",
 {"restate": "If the pulse decays within T-N chips, then over an N-chip window each subcarrier is a constant-frequency tone on a DFT bin, so an N-point FFT separates them perfectly.",
  "attack": "T=N+small with long pulse: separation fails (script); excluded by reading 'the frequency pulse has time to decay' as a hypothesis, and hedged at l. 139.",
  "proof_steps": "T>N implies decay: GAP (needs L <= T-N); constant frequency implies DFT orthogonality: OK",
  "hypothesis_ledger": "T>N stated; pulse length <= T-N implicit but acknowledged l. 139; bin-aligned tones implicit (spacing 1/(N T_chip), matches l. 147)",
  "cross_statement": "consistent with C17 (repeated symbol, zero shift, constant frequency) and l. 163/169 (T=N gives ICI)."},
 "prove", "With explicit hypotheses L <= T-N and bin-aligned tones: sum_k exp(2 pi i (n-m) k/N) = N [n=m].",
 checks=["checks/C20_fft_orth.py"],
 stated="l. 139 (frequency pulse may not have fully decayed; crosstalk may remain); l. 147 ('largely decayed')",
 alt=["literal: T>N alone suffices -- false for pulse length > T-N",
      "intended: T-N >= pulse length -- true"]))

with open(os.path.join(AD, "audit", "adversary_B.json"), "w", encoding="utf8") as f:
    json.dump({"reviews": rv}, f, ensure_ascii=False, indent=1)
print("ok", len(rv))
