import json
ck="checks/E_C33_C35_gysin_bookkeeping.py"
out="""s_k table: {0..10: 0, 12: 1, 14: 0, 16..22: 1, 24: 2, 26: 1, 28: 2}
C33: even a+b>=14 with s_{a+b+4}=0: []   (checked a+b<2000)
C35: smallest k with s_k>1: 24, s_24 = 2
Thm 3.13 vs LES bookkeeping mismatches (|lambda|<=12): []
pure-weight classes: (10,10) Q(-11) x1, (12,12) Q(-13) x1, (14,14) Q(-15) x1, (16,16) Q(-17) x2 ...; all have a=b even
H2(M2,V_{10,10}) = Q(-11) (weight 22 = a+b+2), multiplicity 1"""
def R(cid, conf, restate, attack, steps, ledger, cross, hint, note, ev, checks, alts=None, outcome="NO_DEFECT_FOUND"):
    return {"claim_id":cid,"outcome":outcome,"error_detected":False,"confidence":conf,"severity":None,
            "category":None,"defect_location":None,"exact_quote":None,"evidence":ev,
            "missing_hypothesis":None,"stated_elsewhere":None,"counterexample":None,"checks":checks,
            "passes":{"restate":restate,"attack":attack,"proof_steps":steps,"hypothesis_ledger":ledger,"cross_statement":cross},
            "alternate_readings":alts or [],"prover_hint":hint,"prover_note":note,"new_claim_suggested":None}
reviews=[
R("C31",0.7,
 "Given H^1(M_2,V_λ) (Thm 3.8) and H^2(M_2,V_λ) (Thm 3.13), H^3(M_2,V_λ) is determined from H^•(A_{1,1},V_λ), H^•(A_2,V_λ) via Euler characteristics in K_0; Table 1 lists H^•(M_2,V_λ) for |λ|≤12.",
 "Since H^k(M_2,V_λ)≠0 only for k∈{1,2,3} (λ≠0, §3.2), e(M_2,V_λ) = −H^1+H^2−H^3 in K_0, and e(M_2)=e(A_2)−e(A_{1,1})(−1) by the Gysin sequence; so H^3 is determined in K_0 (i.e. up to semisimplification) once H^1,H^2 are known. For λ=0 the classical H^•(M_2,Q) is used. No instance breaks the reasoning. Table 1 itself is absent from the manuscript, so its entries cannot be checked; the later claim (§4.1) that M_{2,n} is mixed Tate exactly for n<10 is consistent with S_12 first appearing at λ=(10,0) (and the S_{a−b+2} / Siegel-cusp contributions needing a−b≥10 or |λ|≥14).",
 "Euler-characteristic step OK (only up to semisimplification, which the paper states in 3.1/footnote 5).",
 "Uses λ≠0 vanishing outside k∈{1,2,3} (stated §3.2).",
 "Consistent with Thm 3.8, 3.13 and §4.1.",
 "unclear","Not formalisable: the claim is a pointer to an absent Table 1; the Euler-characteristic reasoning is sound in K_0.",
 "Euler-characteristic bookkeeping is valid in the Grothendieck group because H^•(M_2,V_λ) is concentrated in degrees 1–3 for λ≠0. **Table 1 is not in the manuscript**, so its contents cannot be audited (a gap of the excerpt, not a checkable defect).",[]),
R("C32",0.7,
 "Remark: H^•(M_2,V_λ) for |λ|≤4 was computed earlier in [Tom24] via Vassiliev–Gorinov and Leray–Serre.",
 "Consistency only: the paper's own results for |λ|≤4 are H^1=Q(−3) at (2,2) (Thm 3.8) and H^2=Q(−a−2) for a>b>0, a+b∈{4} i.e. (3,1) giving Q(−5) (Thm 3.13), 0 otherwise. These are the known values (H^1(M_2,V_{2,2})=Q(−3), H^2(M_2,V_{3,1})=Q(−5)). No contradiction.",
 "Citation; no proof.","—","Consistent with Thm 3.8 and Thm 3.13 for |λ|≤4.",
 "unclear","Citation remark; nothing to formalise.","Citation of [Tom24]; internally consistent with Thm 3.8/3.13 on |λ|≤4.",[]),
R("C33",0.85,
 "For even λ=(a,b) with a+b≥14: by the Gysin LES, H^2(M_2,V_λ) ≅ coker(H^0(A_{1,1})(−1)→H^2(A_2)) ⊕ ker(H^1(A_{1,1})(−1)→H^3(A_2)) up to ss. Claim: this equals Q(−b−1)^{s_{a+b+4}−1} if a=b even, 0 otherwise, possibly plus a summand of S_{a−b+2}(−b−1).",
 "Computed: s_{a+b+4}>0 for every even a+b≥14 (a+b+4≥18 even; s_k=0 only for k<12 or k=14). Hence (i) for a=b even the Gysin map on H^0 is nonzero [Pet16] so coker = Q(−b−1)^{s−1}; (ii) for a>b the summand Q(−2−a) of H^1(A_{1,1})(−1) injects (Watanabe, needs s>0); (iii) the only unresolved piece is ker on S_{a−b+2}(−b−1) (twist: S_{a−b+2}(−b) from Prop 3.5, then (−1)). For a=b odd every relevant group vanishes, matching '0 otherwise'; for a=b, H^1(A_{1,1})=0 so the conjecture is in fact proven there. Also checked that the same bookkeeping reproduces Thm 3.13 exactly for |λ|≤12 (no mismatches).",
 "coker on H^0: OK (Pet16, s>0); Q(−2−a) injects: OK (Wat18, s>0); remaining S-kernel: OK as stated (left open); relies on §3.9 assumption that other H^3(A_2) terms share no constituent with H^1(A_{1,1})(−1) — stated in paper.",
 "λ even used (Prop 3.5, 3.7 hypotheses); a+b≥14 used only to guarantee s_{a+b+4}>0.",
 "Consistent with Prop 3.5, 3.7, 3.9, Thm 3.13. Note (not in this claim): §3.9 and §3.11 write 'H¹(A_{1,1}, V_{a,b})(-1) ≅ S_{a-b+2}(-b) ⊕ Q(-1-a)', omitting the (−1) twist (should be S_{a−b+2}(−b−1) ⊕ Q(−2−a)); 3.17 uses the correct twist. Notational slip, not load-bearing here.",
 "prove","Formal core: for even n≥14, cuspDim(n+4)>0 — case split n+4 mod 12 with n+4≥18.",
 "Script output:\n```\n"+out+"\n```",[ck]),
R("C34",0.65,
 "Remark: the boundary-stalk method cannot prove nonvanishing of the Gysin map on S_{a−b+2}(−1−b), because the summand S_{a−b+2}(−1−b)^{s_{a+b+4}} of H^3(A_2,V_{a,b}) is endoscopic and lies in inner (interior) cohomology.",
 "Matches the known structure of [Pet15, Thm 2.1]: the endoscopic contribution s_{a+b+4}·S[a−b+2](−b−1) lies in H^3_! (inner cohomology), whereas Q(−2−a)^{s_{a+b+4}} and Q(−b−1) classes are Eisenstein. Classes in inner cohomology restrict to zero on deleted neighbourhoods of the boundary, so a stalk computation at a boundary point cannot detect them — the heuristic is coherent. No checkable defect.",
 "Heuristic remark; no proof given.","—","Consistent with §3.9 (summand list) and §3.11 (open S-part).",
 "unclear","Automorphic heuristic; not formalisable.","Heuristic remark consistent with the known endoscopic/Eisenstein split of H^3(A_2,V_λ).",[]),
R("C35",0.9,
 "Pure-weight (weight a+b+2) classes in H^2(M_2,V_{a,b}) occur only for a=b even; the first is at λ=(10,10) since 24 is the least k with s_k>1; H^2(M_2,V_{10,10})≅Q(−11).",
 "Weights of the possible constituents: Q(−b−1) has weight 2b+2 = a+b+2 iff a=b (pure); Q(−a−2) has weight 2a+4 > a+b+2 for a>b; S_{a−b+2}(−b−1) has weight a+b+3; S_12(−1) at (10,0) has weight 13 ≠ 12. So pure classes come only from Q(−b−1)^{s_{2b+4}−1}, a=b even, needing s_{2b+4}≥2; least k with s_k≥2 is 24 → b=10. For a=b the S-ambiguity of 3.17 is vacuous (H^1(A_{1,1})=0), so H^2(M_2,V_{10,10}) = Q(−11)^{s_24−1} = Q(−11) unconditionally. Verified by script.",
 "s_24=2: OK; s_k≤1 for k<24: OK; twist −b−1=−11: OK; purity bookkeeping: OK.",
 "Uses Gysin nonvanishing on H^0 [Pet16] (stated in 3.7).",
 "Consistent with C33 (3.17) and Thm 3.13 (no pure classes for |λ|≤12).",
 "prove","cuspDim 24 = 2 and ∀ k<24, cuspDim k ≤ 1 by decide; least even a with cuspDim(2a+4)≥2 is 10.",
 "Script output:\n```\n"+out+"\n```",[ck]),
]
json.dump({"reviews":reviews},open("audit/adversary_E.json","w",encoding="utf8"),ensure_ascii=False,indent=1)
print("ok")
