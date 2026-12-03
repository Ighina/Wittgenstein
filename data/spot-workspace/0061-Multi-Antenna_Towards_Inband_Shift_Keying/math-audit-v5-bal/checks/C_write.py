import json, os
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
paper = open(r'../paper.md', encoding='utf8').read()
R = []


def rv(**k):
    base = dict(outcome="NO_DEFECT_FOUND", error_detected=False, severity=None, category=None,
                defect_location=None, exact_quote=None, missing_hypothesis=None,
                stated_elsewhere=None, counterexample=None, alternate_readings=[],
                new_claim_suggested=None)
    base.update(k)
    if base["exact_quote"]:
        assert base["exact_quote"] in paper, base["claim_id"]
    R.append(base)


A = "checks/C21_C24_arith.py"
rv(claim_id="C21", confidence=0.97, checks=[A],
   evidence="Exact: $64\\times1.25\\,\\text{Msym/s}\\times2\\,\\text{bit}=160$ Mbit/s; $1/1.25\\,\\text{MHz}=800$ ns. Script: `C21 rate Mbit/s: 160  period ns: 800`.",
   passes={"restate": "N=64, QPSK (2 bit/sym), 1.25 Msym/s per subcarrier => 160 Mbit/s total, symbol period 800 ns.",
           "attack": "Recomputed exactly with Fractions; matches.",
           "proof_steps": "single arithmetic step OK",
           "hypothesis_ledger": "N, QPSK, symbol rate all stated in l.145.",
           "cross_statement": "Consistent with C23 (chip 800/70 ns) and band 87.5 MHz < 100 MHz."},
   prover_hint="prove", prover_note="norm_num: 64*(5/4)*2 = 160 and 1/(5/4 * 10^6) = 8e-7.")
rv(claim_id="C22", confidence=0.7, checks=[A],
   evidence="Chip duration $800/70=11.43$ ns; $91.4/11.43=7.9975\\approx 8$ chips. For BT=0.1 the Gaussian filter has $\\sigma=\\sqrt{\\ln 2}/(2\\pi BT)=1.325$ chips, so a $\\pm3\\sigma$ truncation spans 7.95 chips; an 8-chip truncation is the natural choice. Truncation rule is not stated, so not exactly checkable, but 91.4 ns = 8 chips is self-consistent. Script: `91.4/chip = 7.9975`, `+-3sigma span: 7.95`.",
   passes={"restate": "Gaussian-filtered rect pulse with BT=0.1, time-scaled to the chip duration 800/70 ns, truncated to 91.4 ns.",
           "attack": "91.4/11.4286 = 7.9975 -> 8 chips (rounding); Gaussian +-3 sigma = 7.95 chips. No inconsistency.",
           "proof_steps": "no proof; scaling step GAP (truncation length unstated) but consistent",
           "hypothesis_ledger": "Implicitly uses T=70 from l.147 (forward reference); 'fit the new data rate' must mean the chip rate 87.5 Mchip/s, not the symbol rate (which would give microsecond pulses).",
           "cross_statement": "Consistent with C23; pulse (91.4 ns) longer than T-N=6 chips (68.6 ns), matching 'largely decayed' and the residual ICI of Table I."},
   alternate_readings=["'scale to fit the new data rate' = symbol rate 1.25 Msym/s: pulse would be microseconds, contradicting 91.4 ns; the chip-rate reading gives exactly 8 chips, so the charitable reading survives."],
   prover_hint="unclear", prover_note="Formalise as |8*800/70 - 91.4| < 0.05 (pulse = 8 chips); truncation length itself is not derivable from the text.")
rv(claim_id="C23", confidence=0.93, checks=[A],
   evidence="$T_c=800/70$ ns, FFT window $N T_c=731.4$ ns, spacing $1/(N T_c)=1.3671875$ MHz -> 1.37 MHz; total $64\\times1.367=87.5$ MHz fits the 100 MHz channel. Script: `C23 spacing MHz 1/(N Tc): 1.3671875  total band MHz: 87.5`.",
   passes={"restate": "With T=70 chips per 800 ns symbol and an N=64-chip FFT window, spacing = 70/(64*800 ns) = 1.367 MHz.",
           "attack": "Reading spacing = 1/(800 ns) = 1.25 MHz would not match; the reading tied to the N-chip FFT window (l.137) gives 1.367 -> 1.37 exactly.",
           "proof_steps": "arithmetic OK",
           "hypothesis_ledger": "T=70, N=64, 800 ns stated.",
           "cross_statement": "Consistent with C20 (N-point FFT over N chips) and C21."},
   alternate_readings=["spacing = symbol rate 1.25 MHz (does not match 1.37); the FFT-window reading (l.137) is intended and matches."],
   prover_hint="prove", prover_note="norm_num: 70/(64*800e-9) = 1367187.5, so |x/1e6 - 1.37| < 0.005.")
rv(claim_id="C24", outcome="PROOF_DEFECT", error_detected=True, confidence=0.78, severity="minor",
   category="Sign/Arithmetic error",
   defect_location="Section IV, l. 171, first two sentences",
   exact_quote="The temporal combining gain is 18.1 dB.",
   checks=[A],
   evidence="The paper defines the temporal combining gain as the factor $T$ (l. 11: 'Coherent superposition within the receiver improves the SNR by a factor of T'). With $T=70$: $10\\log_{10}70=18.45$ dB, not 18.1 dB. 18.1 dB is $10\\log_{10}64=18.06$ dB, i.e. the beamforming gain $N$ of l. 7. The next sentence says the gain 'can slightly exceed 18 dB as T = 70 > N = 64', attributing the excess over the 18 dB beamforming gain to $T>N$; that excess is $10\\log_{10}(70/64)=0.39$ dB, giving 18.45 dB. Under the other reading (only the $N=64$ chips inside the FFT window are combined, 18.06 dB) the gain is independent of $T$, so the justification 'as T = 70 > N = 64' is false. Either way l. 171 is internally inconsistent. Script: `10log10 N = 18.0618  10log10 T = 18.4510`.",
   passes={"restate": "Temporal combining gain (10 log10 of the number of coherently combined repetitions) = 18.1 dB, exceeding the ~18 dB beamforming gain because T=70>N=64.",
           "attack": "10log10(70)=18.45 dB != 18.1; 18.1 = 10log10(64).",
           "proof_steps": "value 18.1 dB WRONG under the paper's own definition (gain = T, l.11) with T=70; explanatory sentence inconsistent with the value",
           "hypothesis_ledger": "T=70 (l.147), N=64 (l.145), gain factor T (l.11, C04).",
           "cross_statement": "Contradicts C04 (gain factor T) instantiated at T=70; matches C03 at N=64 instead."},
   alternate_readings=["gain = 10log10 T (l.11): 18.45 dB, value 18.1 wrong",
                       "gain = 10log10 N (only FFT-window chips combined): 18.06 dB, value OK but 'as T = 70 > N = 64' justification wrong since the gain would not depend on T"],
   prover_hint="refute", prover_note="With gain := 10*log10 T, T=70: 10*log10 70 > 18.4, so it is not 18.1 (to 0.05).")
rv(claim_id="C25", confidence=0.72, checks=["checks/C25_centre_omega.py"],
   evidence="Enumerating $\\omega\\in\\{0,1\\}^3$ for QPSK and minimising the maximal phase-shift deviation (proxy for maximal instantaneous-frequency deviation from band centre). At the exact centre there is a tie between $\\{0,\\pi/2,\\pi,-\\pi/2\\}$ and $\\{0,\\pi/2,-\\pi,-\\pi/2\\}$. A carrier slightly above the centre has the unique minimiser with $-\\pi$; slightly below, $+\\pi$. With $N=64$ even no carrier sits exactly at the centre, so 'the centered carrier' (a middle carrier) uses $-\\pi$ only and its PSD is asymmetric. Script: `offset 0.5 -> [((0, 1, 1), [0.0, 0.5, -1.0, -0.5])]`.",
   passes={"restate": "Under the min-max-deviation rule (l.123) the centre subcarrier's QPSK shift set is {0, pi/2, -pi, -pi/2}; -pi but not +pi occurs, hence asymmetric PSD.",
           "attack": "Exact centre gives a tie; with N even the middle carrier above centre breaks it toward -pi. Survives.",
           "proof_steps": "tie-break GAP (unspecified) but resolved by N even / small offset",
           "hypothesis_ledger": "Uses l.123 heuristic, QPSK M=4.",
           "cross_statement": "Consistent with C18 and with l.73 (+pi and -pi differ spectrally in CPFSK)."},
   alternate_readings=["exact-centre carrier (N odd): tie, either sign admissible; claim then depends on an arbitrary tie-break, not an error"],
   prover_hint="prove", prover_note="Finite enumeration over omega in {0,1}^3 with positive carrier offset: unique minimiser contains -pi, not +pi.")
rv(claim_id="C26", outcome="PROOF_DEFECT", error_detected=True, confidence=0.68, severity="critical",
   category="Cross-statement inconsistency",
   defect_location="Section V Conclusions, l. 173 (rests on the space/time exchange argument of l. 7-11)",
   exact_quote="Transmit beamforming is a spatial repetition code and can be replaced by a temporal repetition code without reducing the data rate or the link budget.",
   checks=["checks/C26_snr_compare.py"],
   evidence="The two gains being equated are measured against different baselines. Beamforming's factor $N$ (l. 7, C03) is an array gain relative to one antenna with the same total power, and it requires the transmit phases to be aligned to the receiver. The temporal factor $T$ (l. 11, C04) is relative to the per-chip SNR of one subcarrier, and in MA-TISK each subcarrier carries only $P_{tot}/N$ of the power. With $T\\approx N$ that gain exactly cancels the $1/N$ power split, leaving the per-symbol SNR of a single antenna with power $P_{tot}$. Take $N$ antennas, total power $P$, per-chip noise $\\sigma^2$ and one symbol per chip in both schemes (equal data rate). Beamforming gives SNR $NP/\\sigma^2$; MA-TISK (subcarrier $k$ on antenna $k$, $N$-point FFT) gives $P/\\sigma^2$. Under a per-antenna amplitude constraint $a$ the values are $N^2a^2/\\sigma^2$ and $Na^2/\\sigma^2$. Either way MA-TISK's link budget is $10\\log_{10}N$ worse (18 dB at $N=64$). Monte-Carlo: `BF SNR (dB): 18.06  MA-TISK SNR (dB): 0.17  difference: 17.89 dB (10log10 N = 18.06)`; single antenna with power $P$: 0.00 dB. The space/time exchange of l. 9 holds for a repetition gain bought with rate. The array gain of beamforming is bought with channel knowledge instead, and MA-TISK explicitly does without that (l. 185: no beam alignment).",
   passes={"restate": "N Tx antennas, single Rx antenna, AWGN: MA-TISK (N subcarriers one per antenna, temporal repetition T~N) attains the same data rate and received SNR as N-antenna transmit beamforming.",
           "attack": "Equal-rate, equal-power comparison computed analytically and by simulation: beamforming leads by factor N under both total-power and per-antenna-power normalisations.",
           "proof_steps": "l.7 gain N vs single antenna: OK; l.11 gain T vs per-chip SNR: OK alone; l.9/l.173 equating them: WRONG (different baselines; the 1/N power split over subcarriers is ignored)",
           "hypothesis_ledger": "Unstated: that the temporal combining gain is additional to, not a compensation for, the per-subcarrier power split. Also unstated: beamforming needs CSIT, which MA-TISK lacks.",
           "cross_statement": "C03 and C04 each hold with their own baselines but are not commensurable; C24's 'temporal combining gain' cannot be set against the 18 dB array gain."},
   alternate_readings=["'link budget' with per-antenna or total power fixed: the factor-N loss appears under both",
                       "spatial repetition without coherent alignment (no CSIT): beamforming then has no array gain and the claim holds trivially, but this contradicts l.5/l.7 ('concentrates the signal energy around the receiving unit')"],
   prover_hint="refute",
   prover_note="Model y = sum_k a h_k x_k + n with |h_k|=1. BF: x_k = conj(h_k) s gives N^2 a^2/sigma^2. FDM over N chips plus FFT gives N a^2/sigma^2 per symbol at the same rate. Ratio N > 1 for N >= 2.")
rv(claim_id="C27", confidence=0.82, checks=[A],
   evidence="At fixed occupied bandwidth $B$, spacing is $B/N$ and symbol period $T T_c=(T/N)\\,N/B$, which grows linearly in $N$ at fixed $T/N$. Script: `[200, 800, 3200] ns` for $N=16,64,256$ at $B=87.5$ MHz. The transition (pulse of about 8 chips, $T_c\\approx 1/B$) is fixed in absolute time, so its fraction of the symbol, about $8/T$, shrinks as $N$ (and $T>N$) grows, which supports l. 155.",
   passes={"restate": "Fixed total bandwidth => symbol period proportional to N; transition fraction ~ pulse/(T Tc) -> 0 as N grows.",
           "attack": "Claim is qualitative (monotone in N); holds under the fixed-bandwidth model.",
           "proof_steps": "bandwidth-division argument OK",
           "hypothesis_ledger": "Implicit: fixed total bandwidth, T scaled with N (T>N, l.137).",
           "cross_statement": "Consistent with C23 (spacing 1/(N Tc)) and C20."},
   prover_hint="prove", prover_note="Symbol period = T*Tc with Tc ~ 1/B and T > N: monotone increasing in N for fixed B and T/N.")
json.dump({"reviews": R}, open("audit/adversary_C.json", "w", encoding="utf8"), ensure_ascii=False, indent=1)
print("ok", len(R))
