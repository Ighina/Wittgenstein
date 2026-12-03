import json,sys
paper=open(sys.argv[1],encoding='utf-8').read()
q="The phase is changed by temporarily lowering the frequency."
q2="Changes are predominantly directed towards the center of the frequency band."
q3="For the leftmost subcarrier, this consideration holds vice versa."
for s in (q,q2,q3): assert s in paper, s
rev={"claim_id":"C33","outcome":"PROOF_DEFECT","error_detected":True,"confidence":0.8,"severity":"minor",
"category":"Cross-statement inconsistency",
"defect_location":"Sec. V Numerical results, description of Fig. 2 (l. 156)",
"exact_quote":q,
"evidence":("Design rule (l. 130-134): a higher/lower instantaneous frequency gives a positive/negative phase shift; positive (negative) deviations create regrowth at higher (lower) frequencies; for the rightmost subcarrier upward deviation is out-of-band, and \"For the leftmost subcarrier, this consideration holds vice versa\" -- i.e. a downward deviation of the leftmost subcarrier radiates out of band, so the leftmost subcarrier must realise its phase shifts by *raising* the frequency (set $\{+3\pi/2,+\pi,+\pi/2,0\}$). "
"l. 162 says the instantaneous frequencies \"always keep between the lowest and highest subcarrier frequency\" and \"Changes are predominantly directed towards the center of the frequency band\"; for the leftmost (lowest) subcarrier, any lowering would leave that range. "
"Decoded Fig. 1 (checks/C33_Figure0_l173.jpg, signed baseband frequency in MHz): the bottom trace at about $-43$ MHz moves *up* (to about $-35$ / $-22$ MHz) at both transitions (t=0 and t=200 ns). "
"So l. 156 'temporarily lowering the frequency' contradicts the paper's own rule, l. 162, and Fig. 1. Only under the non-standard reading 'lowering |baseband frequency|' (the oscillation in Fig. 2's real part does slow down, checks/C33_Figure1_l177.jpg) would it hold, but the paper uses signed frequency throughout (Fig. 1 axis, l. 130), and in RF terms the leftmost carrier is raised toward the centre."),
"missing_hypothesis":None,"stated_elsewhere":None,"counterexample":"Fig. 1 trace of leftmost subcarrier (approx -43 MHz) rises at t=0 and t=200 ns; l.132-134 require upward (in-band) deviation for the leftmost subcarrier.",
"checks":["checks/C33_extract_figs.py","checks/C33_write.py"],
"passes":{"restate":"Claim: for the leftmost (lowest-frequency) subcarrier, Fig. 2's phase transitions are realised by a temporary decrease of the instantaneous frequency.",
"attack":"Compared with the design rule (l.132-134), l.162 and decoded Fig. 1; all three require/show an upward deviation for the leftmost subcarrier.",
"proof_steps":"No proof; descriptive statement. Consistency with C14/C15 design: WRONG direction.",
"hypothesis_ledger":"Depends on design rule l.132-134 (leftmost: vice versa of rightmost => raise frequency). Statement violates it.",
"cross_statement":"Contradicts l.132-134 ('vice versa' for leftmost), l.134 ('For subcarriers left of the center frequency, these considerations hold vice versa'), l.162 (changes towards centre, within subcarrier range), l.164 (in-band direction of deviations), and Fig. 1."},
"alternate_readings":["Signed (baseband/RF) frequency: claim false, contradicts design rule and Fig. 1.","Magnitude of baseband frequency |f|: true for the leftmost subcarrier (f<0 moves toward 0), but the paper never uses this convention; uncharitable to read the error away this way only partially -- reported with confidence 0.8."],
"prover_hint":"refute","prover_note":"Under the paper's signed-frequency convention the leftmost subcarrier must raise its frequency (l.132-134, l.162, Fig. 1); 'lowering' is the wrong direction.",
"new_claim_suggested":None}
json.dump({"reviews":[rev]},open(sys.argv[2],'w',encoding='utf-8'),indent=1,ensure_ascii=False)
print("ok")
