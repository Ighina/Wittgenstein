import json, os
AUD = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = open(os.path.join(AUD, '..', 'paper.md'), encoding='utf-8').read()
q13 = "during the sinusoidal phase, i.e. \\( L_s \\leq s < SN - L_e \\)"
assert q13 in P
q156 = "The phase is changed by temporarily lowering the frequency."
assert q156 in P
chk = ["checks/C10_C16_batchB.py"]


def R(cid, outcome, err, conf, sev, cat, loc, quote, ev, passes, hint, note, alt=None, new=None, checks=chk):
    return dict(claim_id=cid, outcome=outcome, error_detected=err, confidence=conf, severity=sev, category=cat,
                defect_location=loc, exact_quote=quote, evidence=ev, missing_hypothesis=None, stated_elsewhere=None,
                counterexample=None, checks=checks, passes=passes, alternate_readings=alt or [], prover_hint=hint,
                prover_note=note, new_claim_suggested=new)


rv = []
rv.append(R("C09", "NO_DEFECT_FOUND", False, 0.85, None, None, None, None,
 "Under the paragraph's set-up (l.70: 'the exact discrete Fourier transform', so $F_b=F$ = $T\\times T$ DFT for every $b$, $T$ integer), $f_{b,n,t}=e^{2\\pi j tn/T}$; if $x_{b,n}=c$ then $t_n[bT+t]=c\\,e^{2\\pi j tn/T}=c\\,e^{2\\pi j (bT+t)n/T}$ since $e^{2\\pi j bn}=1$: a single complex sinusoid. The non-integer $T=18.375$ of l.154 belongs to the modified MA-TISK waveforms, not to this exact-DFT statement, so the phase-discontinuity lead does not apply.",
 {"restate": "x_{b,n}=c for all b, F_b = DFT_T for all b => t_n(k)=c exp(2 pi j k n/T), k=0..BT-1.",
  "attack": "Non-integer T and b-dependent F_b are excluded by the exact-DFT set-up of l.70; any constant c works.",
  "proof_steps": "single step (period-T periodicity of exp(2 pi j t n/T)): OK",
  "hypothesis_ledger": "uses F_b=F (same DFT each block) and integer T; both implicit in l.54/l.70.",
  "cross_statement": "Eq.(7) uses frequency n/N rather than n/T; for the exact DFT with T=N these coincide. No conflict with C08."},
 "prove", "Rewrite index k=bT+t and use exp(2 pi i b n)=1 for integers b,n.",
 alt=["If F_b is read with subcarrier frequency n/N (eq. 7 convention) and T*n/N is not an integer, block-wise phase restart gives jumps; excluded by 'exact discrete Fourier transform' (T x T DFT)."], checks=[]))
rv.append(R("C10", "NO_DEFECT_FOUND", False, 0.93, None, None, None, None,
 "For $\\mathcal A=\\{c\\,w^k\\}$, $w=e^{2\\pi j/M}$, every ratio $a'/a=w^{k'-k}$ is an $M$-th root of unity and all $M$ occur. Exact check over phases in turns (script loops $M=1..12$, offsets $0,1/(2M),1/7$): `C10/C11: |ratios|=M and |jump pairs|=M^2` (assertions pass).",
 {"restate": "|{a'/a : a,a' in A}| = |A| for regular M-PSK A.",
  "attack": "M=1,2, rotated constellations all hold. Counting +pi/2 and -3pi/2 separately concerns realisation (C15), not phase jumps mod 2 pi.",
  "proof_steps": "no proof given; one-line cyclic-group argument OK",
  "hypothesis_ledger": "'regular' (equal spacing) is used; for irregular PSK the count can reach M(M-1)+1.",
  "cross_statement": "Consistent with C11 (|A|^2 patterns) and C15 (4 shifts for QPSK)."},
 "prove", "Ratio set = {w^m : m in ZMod M}, which has card M."))
rv.append(R("C11", "NO_DEFECT_FOUND", False, 0.85, None, None, None, None,
 "Since eq. (5) multiplies $f_{b,n}$ by $x_{b,n}$, the transition segments need only the incoming jump $x_{b,n}/x_{b-1,n}$ (first $L_s$ samples) and the outgoing jump $x_{b+1,n}/x_{b,n}$ (last $L_e$ samples); by C10 each takes $|\\mathcal A|$ values, so $|\\mathcal A|^2$ patterns, matching $d\\in\\{1,\\dots,|A|^2\\}$. Script: distinct (jump, jump) pairs over all symbol triples $=M^2$ for $M\\le 12$.",
 {"restate": "Number of (incoming jump, outgoing jump) pairs = |A|^2.",
  "attack": "Dependence on absolute symbols would give |A|^3, but the factor x_{b,n} in eq.(5) carries the absolute phase, so only ratios matter.",
  "proof_steps": "product rule + C10: OK",
  "hypothesis_ledger": "implicit: q depends on data only through the two jumps; consistent with eq.(5).",
  "cross_statement": "Eq.(8) averages over |A|^2 values of d, consistent."},
 "prove", "Image of A^3 under (a,b,e) -> (b/a, e/b) is (ratio set)^2, card |A|^2."))
rv.append(R("C12", "NO_DEFECT_FOUND", False, 0.92, None, None, None, None,
 "Immediate from eq. (7): for $L_s\\le s<ST-L_e$ the entry $e^{2\\pi j sn/(SN)}$ does not involve $d$, so $\\frac{1}{|A|^2}\\sum_d f=f$ there.",
 {"restate": "For s in [L_s, ST-L_e), f^{(S)}_{b,n,s} is independent of d; the average equals it.",
  "attack": "Interval non-empty since L<ST; nothing to break.",
  "proof_steps": "direct from (7): OK",
  "hypothesis_ledger": "L<ST (l.99) only for non-emptiness.",
  "cross_statement": "Same interval as eq.(7); contrast with l.119 (C13) which writes SN instead of ST."},
 "prove", "Average of a constant over |A|^2 terms.", checks=[]))
rv.append(R("C13", "COUNTEREXAMPLE", True, 0.72, "minor", "Cross-statement inconsistency",
 "Sec. IV.A.1 Power Amplifier, first sentence (l.119)", q13,
 "Eq. (7) defines the sinusoidal phase as $L_s\\le s<ST-L_e$ (repeated at l.103 and l.109). Line 119 restates it as $L_s\\le s<SN-L_e$. The paper itself has $T\\neq N$: l.154 uses $T=18.375$, $N=16$, and l.168 notes 'T = 18.375 > N = 16'. Then $SN-L_e<ST-L_e$ and the 'i.e.' names a strictly shorter interval. Script output: `C13 S=8: S*T=147, S*N=128, sinusoidal samples dropped by SN bound = 19`; `S=16: S*T=294, S*N=256, ... = 38`. The two coincide only when $T=N$. The engineering conclusion (no D/A conversion in the sinusoidal phase) survives with the correct bound, so the defect is minor and local (N written for T).",
 {"restate": "l.119 claims the sinusoidal phase is L_s<=s<SN-L_e; by eq.(7) it is L_s<=s<ST-L_e.",
  "attack": "Paper's own instance T=18.375, N=16: intervals differ by S(T-N) samples.",
  "proof_steps": "'i.e.' identification: WRONG unless T=N",
  "hypothesis_ledger": "would need T=N, which the paper explicitly drops in Sec. V.",
  "cross_statement": "Conflicts with eq.(7) l.99, l.103, l.109 (all ST)."},
 "refute", "Witness T=147/8, N=16, S=8, L_s=L_e=1: s=130 lies in [L_s, ST-L_e) but not in [L_s, SN-L_e).",
 alt=["SN as a typo for ST: then the statement is fine and the defect is a symbol mismatch only.",
      "T=N as a standing assumption of Sec. IV: not stated; Sec. V uses T != N with the same MA-TISK transmitter."]))
rv.append(R("C14", "NO_DEFECT_FOUND", False, 0.92, None, None, None, None,
 "Phase shift $=\\int\\Delta f$; tripling the (negative) deviation over the same duration triples the shift: $3\\cdot(-\\pi/2)=-3\\pi/2$, and $e^{-3\\pi j/2}=e^{\\pi j/2}$ (script: `C14: 0`). So the +pi/2 symbol change is realised.",
 {"restate": "If deviation -D over duration tau gives -pi/2, deviation -3D gives -3pi/2 == +pi/2 mod 2 pi.",
  "attack": "Same pulse shape scaled by 3 ('three times as much'); linearity of the integral is then exact.",
  "proof_steps": "linearity OK; 2 pi-periodicity OK",
  "hypothesis_ledger": "phase = integral of instantaneous frequency deviation (l.128-130).",
  "cross_statement": "Consistent with C15 set for the rightmost subcarrier {0,-pi/2,-pi,-3pi/2}."},
 "prove", "exp(-3 pi i/2) = exp(pi i/2) by 2 pi i-periodicity of exp."))
rv.append(R("C15", "NO_DEFECT_FOUND", False, 0.9, None, None, None, None,
 "Each listed set is four consecutive multiples of $\\pi/2$, hence a complete residue system mod $2\\pi$: script residues mod 4 are `[0, 1, 2, 3]` for all four sets, so each set realises every QPSK transition.\n\nSide finding (not part of C15): l.156 says for the **leftmost** subcarrier 'The phase is changed by temporarily lowering the frequency.' By l.134 the rightmost subcarrier lowers its frequency and 'For subcarriers left of the center frequency, these considerations hold vice versa'; l.162 says changes are 'predominantly directed towards the center of the frequency band'. Lowering at the leftmost subcarrier pushes energy out of band, contradicting the stated rule. Suggested as a separate claim.",
 {"restate": "theta -> exp(i theta) maps each of the 4 sets bijectively onto {1,i,-1,-i}.",
  "attack": "residues checked; no duplicate, no missing class.",
  "proof_steps": "no proof given; residue argument OK",
  "hypothesis_ledger": "none needed.",
  "cross_statement": "l.164 'centered carrier ... phase shifts by -pi, but not by +pi' consistent with set {+pi/2,0,-pi/2,-pi}. Possible conflict at l.156 (leftmost subcarrier lowering frequency) with the direction rule of l.134/l.162."},
 "prove", "Each set = {k*pi/2 : k in m..m+3}; reduce mod 4.",
 new={"location": "Sec. V numerical results, Fig. 2 description (l.156)", "quote": q156,
      "claim": "Leftmost subcarrier changes phase by lowering frequency; l.134 ('vice versa' for left subcarriers) and l.162 (changes directed towards band centre) imply it should raise frequency.",
      "type": "Cross-statement inconsistency"}))
rv.append(R("C16", "NO_DEFECT_FOUND", False, 0.85, None, None, None, None,
 "Transitions are explicitly staggered across antennas (l.138: 'not aligned in time'), so antenna $n$'s $L$-sample transition window (last $L_e$ samples of one block + first $L_s$ of the next) can be placed at offset $nL$ modulo the symbol period $ST$. Exhaustive check $ST\\le 24$, $N\\le 9$: windows $[nL,nL+L)$ are disjoint in $\\mathbb Z/ST$ iff $LN\\le ST$ (`True`). So $ST\\ge LN$ suffices (and is necessary for one converter).",
 {"restate": "ST >= LN => N windows of L consecutive samples fit disjointly in a cyclic period of ST samples.",
  "attack": "Equality ST=LN: back-to-back windows, fine. The block-border position of eq.(7) is per antenna and is satisfied with antenna-specific block offsets, which the paragraph assumes.",
  "proof_steps": "no proof; packing argument OK",
  "hypothesis_ledger": "needs staggered symbol timing, stated in the same paragraph.",
  "cross_statement": "Interference caveat in the paper is consistent (others are in sinusoidal phase while one transitions)."},
 "prove", "Place window n at [nL, nL+L); disjoint since (n+1)L <= NL <= ST.",
 alt=["If all antennas had to transition at the same block border (aligned), one DAC could not serve N>1 antennas regardless of ST; the paragraph explicitly excludes alignment."]))
for r in rv:
    if r["exact_quote"]:
        assert r["exact_quote"] in P
json.dump({"reviews": rv}, open(os.path.join(AUD, "audit", "adversary_B.json"), "w", encoding="utf-8"),
          ensure_ascii=False, indent=1)
print("ok", len(rv))
