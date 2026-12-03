"""Assemble audit/verdicts.json for the orchestrate-math-v5 run on paper 0010.

Written by the orchestrator. Pulls each claim's adversary review in verbatim from
audit/adversary_*.json so that `informal_review` is the agent's own JSON, and attaches the
orchestrator's adjudication on top. Run from the audit directory's parent:

    PYTHONUTF8=1 python checks/build_verdicts.py
"""
from __future__ import annotations

import glob
import io
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
AUDIT = os.path.join(os.path.dirname(HERE), "audit")


def load_adversary() -> dict:
    out = {}
    for f in sorted(glob.glob(os.path.join(AUDIT, "adversary_*.json"))):
        d = json.load(io.open(f, encoding="utf-8"))
        revs = d.get("reviews") or d.get("verdicts") or d.get("claims") or d
        if isinstance(revs, dict):
            revs = list(revs.values())
        for r in revs:
            if isinstance(r, dict) and r.get("claim_id"):
                out[r["claim_id"]] = r
    return out


ADV = load_adversary()

# claim_id -> (audit_status, error_detected, confidence, severity, category,
#              refutation_basis, channels, reasoning)
D = {
 "C01": ("REFUTED", True, 0.88, "critical", "Wrong or inconsistent definition", "python",
   ["adversary", "python"],
   "Equation (1) defines the modelling response as pIC50 = 1 / IC50(M), omitting the log10 of "
   "the conventional definition. The claim was not given a Lean statement: a definition cannot "
   "be refuted in isolation, and 'the standard convention is -log10' is a convention, not a "
   "theorem, so the formalisable content is the equation's consistency with the rest of the "
   "paper. That consistency fails by five to nine orders of magnitude, and the failure is "
   "machine-checked (checks/C01_pic50_scale.py): over the nM-mM IC50 range of these inhibitors "
   "1/IC50(M) runs from about 1e4 to 1e9, while Eq. (6) (l. 116) can only output roughly 4.3 to "
   "10.9 on the paper's descriptor ranges, the paper states its residuals are below 1 (l. 112), "
   "and every reported RMSE is between 0.05 and 0.56. Reaching even the bare intercept 2.897 "
   "under Eq. (1) would require IC50 of about 345 mM. Equation (1) therefore does not describe "
   "the quantity the paper actually models, plots (Figs. 2-5) and reports statistics for. "
   "Refutation basis is python, not Lean, because the claim is only PARTIALLY formalisable."),

 "C02": ("PROVED", False, 0.95, None, None, "lean", ["lean", "adversary"],
   "Equation (2) is the textbook Pearson correlation coefficient. The property the paper asserts "
   "of it - that +1/-1 and 0 are the endpoints of its scale, i.e. |r| <= 1 - was frozen as "
   "Claims/C02.lean, passed an independent faithfulness audit (FAITHFUL_WITH_DEVIATIONS, no "
   "excess binders, no vacuity), and was proved in Lean on the first cycle via Cauchy-Schwarz "
   "(Finset.sum_mul_sq_le_sq_mul_sq, then Real.abs_le_sqrt and div_le_one); axioms are the "
   "standard propext, Classical.choice, Quot.sound. The adversary found no defect either, after "
   "exhaustive grids for n <= 4, 200k random samples and a symbolic SOS factorisation of "
   "Vx*Vy - C^2 at n = 3. The population-covariance convention is immaterial: the 1/n factors "
   "cancel in the ratio. Two keys: compiler PASSED plus a faithful audit. "
   "NOT cleared by this proof, and carried instead as a prose imprecision: the paper's gloss "
   "that r = 0 'shows no correlation' should read no *linear* correlation."),

 "C03": ("PROVED", False, 0.93, None, None, "lean", ["lean", "adversary"],
   "Equation (3) is the textbook variance inflation factor. The three properties the paper's use "
   "of it presupposes - VIF >= 1 on 0 <= R^2 < 1, VIF = 1 exactly when R^2 = 0, and strict "
   "monotonicity in R^2, which is what anchors the VIF < 10 cutoff at l. 118 - were frozen as "
   "Claims/C03.lean, audited FAITHFUL_WITH_DEVIATIONS, and proved in Lean on the first cycle "
   "(one_le_one_div, div_eq_one_iff_eq, one_div_lt_one_div_of_lt), standard axioms only. The "
   "adversary independently confirmed the arithmetic, including VIF < 10 <=> R^2 < 0.9. Two keys. "
   "NOT cleared by this proof, and carried as defects of the surrounding text rather than of the "
   "formula: 'indicating statistical significance' (l. 59) misdescribes what VIF measures, and "
   "the paper never says which regression's R^2 enters Eq. (3) - the only R^2 it defines is the "
   "model R^2 of Eq. (4), and substituting that literally would be meaningless (and, given that "
   "Eq. (4) is unbounded above per C05, could even yield a negative VIF)."),

 "C04": ("REFUTED", True, 0.95, "critical", "Wrong formula / invalid identity", "lean",
   ["lean", "adversary", "python"],
   "Equation (4) is the explained-variance ratio SSreg/SStot, not the coefficient of "
   "determination 1 - SSres/SStot that the name 'R-Squared' denotes and that the paper reports "
   "and tests against 0.6. The two agree only when the ANOVA orthogonality identity "
   "SSreg + SSres = SStot holds, i.e. for an in-sample least-squares fit with intercept. The "
   "statement was frozen as Claims/C04.lean with the quantification over arbitrary prediction "
   "vectors, deliberately NOT assuming that identity, because the paper states Eq. (4) "
   "unconditionally in its methods. The independent auditor was asked to decide whether that "
   "unrestricted quantification is faithful or whether the honest outcome is a mere assumption "
   "gap, and found it FAITHFUL, on the ground that the paper then applies this single definition "
   "to its random-forest and neural-network fits (ll. 122, 140), which are not least-squares "
   "projections, so the identity fails for two of the paper's three models even on the training "
   "set. Lean then refuted the claim on the first cycle at n = 2, yexp = (0,1), ypred = (0,0): "
   "Eq. (4) returns 1, an apparently perfect fit, while the true R^2 is -1. Standard axioms only; "
   "`verify` re-run by the orchestrator reports REFUTED with no problems. The adversary had found "
   "the same witness class independently (checks/C04_C05_r2_eq4.py), including an anti-correlated "
   "witness scoring Eq. (4) = 1 against a true R^2 of -3. Two keys: compiler REFUTED plus a "
   "faithful audit. Recorded as an outright mis-statement rather than an ASSUMPTION_GAP precisely "
   "because the missing hypothesis fails for the paper's own models; the hypothesis is named in "
   "`missing_hypothesis` all the same. A correction note: the orchestrator's first draft of this "
   "claim, and the docstring of the frozen C04.lean, assert that the paper applies Eq. (4) to "
   "test-set predictions. The auditor established that it does not - every R^2 the paper reports "
   "is a training-set R^2 (ll. 7, 114, 122, 140, 160), test sets being reported with RMSE only. "
   "The statement is unaffected and was not re-frozen; the argument above is the corrected one."),

 "C05": ("REFUTED", True, 0.94, "minor", "Unbounded quantity used as a bounded criterion", "lean",
   ["lean", "adversary", "python"],
   "The quantity Eq. (4) computes is not confined to [0,1], so 'should be greater than 0.6' "
   "(l. 65) is not a quality test on the scale the paper assumes, and the four values it reports "
   "for it (0.69, 0.82, 0.89 at ll. 114, 122 and 0.92 at l. 7) are not fractions of explained "
   "variation. Frozen as Claims/C05.lean, audited FAITHFUL_WITH_DEVIATIONS, refuted in Lean on "
   "the first cycle at n = 2, yexp = (0,1), ypred = (0,2), where Eq. (4) returns 5; the prover "
   "confirmed on request that the violated conjunct is the upper bound, the lower bound being "
   "trivially true. Standard axioms only; `verify` re-run by the orchestrator reports REFUTED "
   "with no problems. The adversary reached 9 with ypred = (-1,2) and 151 with a constant +10 "
   "bias (checks/C04_C05_r2_eq4.py). Severity is minor, not critical, on both the adversary's and "
   "the auditor's advice: this is the same root defect as C04 seen from the other side - C05 is "
   "implied by C04 given the positive-denominator hypothesis - and must not be counted as a "
   "second independent error. Its added value is the distinct witness class of over-dispersed "
   "predictions. The auditor also corrected the orchestrator's stated reason for believing the "
   "[0,1] bound is presupposed: a one-sided threshold does not by itself require an upper bound "
   "(the paper applies VIF < 10 on the unbounded [1,inf) at l. 118). What carries the "
   "presupposition is the name 'R-Squared', the conventional QSAR 0.6 level calibrated to that "
   "scale, and the four reported values."),

 "C06": ("PROVED", False, 0.94, None, None, "lean", ["lean", "adversary"],
   "Equation (5) is the standard RMSE. The two properties the paper asserts of it - never "
   "negative, and zero exactly when the predictions are exact ('ideally closer to zero', l. 71) - "
   "were frozen as Claims/C06.lean, audited FAITHFUL_WITH_DEVIATIONS, and proved in Lean on the "
   "first cycle (Real.sqrt_eq_zero, div_eq_zero_iff, Finset.sum_eq_zero_iff_of_nonneg), standard "
   "axioms only. The adversary verified both exhaustively for n <= 3 and found no defect. Two "
   "keys. Of the paper's five statistical definitions this is the only one that is both correct "
   "and correctly used. NOT cleared by this proof: RMSE is scale-dependent, so the paper's "
   "cross-model and cross-study comparisons of RMSE values presuppose a settled response scale, "
   "which claim C01 shows the paper does not have."),

 "C07": ("REVIEWED_ERROR", True, 0.74, "minor", "Internal contradiction", "informal",
   ["adversary"],
   "The sentence 'Gini importance varies between 0 and 1, with 0 representing the lowest and best "
   "possible importance' (l. 33) contradicts both of its neighbours - the next sentences say a "
   "higher Gini importance indicates greater impact and that the highest-valued features are the "
   "crucial ones - and contradicts the paper's own practice at l. 120, where the descriptors "
   "selected are those with the highest Gini importance. The adversary reads it as a conflation of "
   "Gini *impurity* (which one minimises) with Gini *importance* (which one maximises), and notes "
   "that the [0,1] range claim itself is fine under scikit-learn's normalisation. No Lean "
   "statement: Gini importance is never defined in the paper, so there is nothing to state. "
   "Confidence is held at the adversary's 0.74 rather than raised, because the paragraph is "
   "visibly garbled - the following sentence, 'A higher Gini importance indicates greater.', has "
   "no object - so a dropped-clause reading ('0 the lowest, [1] the best') cannot be excluded. "
   "Severity minor: nothing numerical depends on the sentence."),

 "C08": ("NOT_FORMALIZABLE", False, 0.0, None, None, "informal", ["adversary"],
   "Equation (6) is a fitted five-descriptor regression. Its coefficients cannot be recomputed or "
   "checked without Tables S1, S2 and S6, which are supplementary and absent from this markdown "
   "reconstruction, so the adversary returned CANNOT_REVIEW at confidence 0.35 and no verdict is "
   "reachable on the fit itself. Unverifiable by construction, not an error. The one check that "
   "needed no supplement - that Eq. (6) can only output values of order 4 to 11, against the 1e4 "
   "to 1e8 that Eq. (1) would produce - does fail, but that defect is Equation (1)'s and is "
   "reported under C01, not here. Recorded without a finding: five descriptors fitted to 21 "
   "compounds is a 4:1 ratio at the edge of the usual QSAR guideline, and no coefficient standard "
   "errors or p-values are given."),

 "C09": ("REVIEWED_OK", False, 0.60, None, None, "informal", ["adversary"],
   "The MLR statistics (R^2 training 0.69, RMSE training 0.16, RMSE test 0.56) do clear the only "
   "acceptance criterion the paper states, R^2 > 0.6 (l. 65), so no defect is established. The "
   "adversary's confidence is 0.60 and is adopted unchanged. Recorded without a finding, because "
   "each is an overclaim rather than a demonstrable error: a test RMSE 3.5 times the training "
   "RMSE does not support the words 'predictively accurate', no test-set R^2 is reported although "
   "the acceptance criterion is stated in terms of R^2, and no external-validation metric (Q^2, "
   "CCC) is given for MLR. These numbers are also the ones the abstract contradicts, which is "
   "reported under C13. Note that the quality measure being cleared is itself defective (C04), so "
   "'clears the stated criterion' is weaker here than it sounds."),

 "C10": ("REVIEWED_ERROR", True, 0.72, "minor", "Cross-statement inconsistency", "informal",
   ["adversary"],
   "The paper gives three mutually inconsistent accounts of the random-forest search space. Line "
   "45 says four parameters were varied and names them - max feature, min_sample_leaf, "
   "min_samples_split, number of estimators - with no max depth. Table 1(a) lists n_estimators, "
   "max depth, min samples split and min samples leaf, with no max-features row. Line 122 then "
   "reports five optimal values, including both 'a max depth of 10' and 'a max feature of 4'. The "
   "reported optimum therefore cannot have come from the stated grid under any single reading. The "
   "adversary's robust core needs no table at all: l. 45 and l. 122 disagree by themselves, so a "
   "row lost in this markdown reconstruction cannot repair it - it only moves which statement is "
   "false. Severity minor: the selected hyperparameters are stated explicitly, so the model is "
   "reproducible even though its provenance is not."),

 "C11": ("REVIEWED_OK", False, 0.65, None, None, "informal", ["adversary"],
   "The ANN description is self-consistent and lies inside Table 1(b)'s grid: 4-(5-5-5)-1 is 3 "
   "hidden layers (grid allows 1-3) of 5 neurons (grid allows 2-8), and the statistics 0.89 / "
   "0.10 / 0.05 agree across ll. 122, 140 and 160. No defect established; the adversary's "
   "confidence of 0.65 is adopted. Recorded without findings: a 4-(5-5-5)-1 network has 91 "
   "parameters fitted to 21 training points, a 4.3:1 over-parameterisation; a test RMSE (0.05) "
   "below the training RMSE (0.10) on a 6-compound test set is a warning sign rather than "
   "evidence of accuracy; the phrase 'one output layer with inhibitory layers' is garbled; and the "
   "n of the 'n-fold cross-validation' at l. 49 is never given. The architecture's one citation is "
   "a mis-citation, reported under C21; the abstract's conflicting figures are reported under C13."),

 "C12": ("REFUTED", True, 0.88, "minor", "Domain/constraint violation", "python",
   ["adversary", "python"],
   "Table 1(a) prints min_samples_split values '1, 2, 3'. The adversary ran the paper's own "
   "toolchain - scikit-learn 1.7.2, which the paper cites as refs. 44/45 - and it rejects the "
   "grid: \"The 'min_samples_split' parameter of RandomForestRegressor must be an int in the "
   "range [2, inf) or a float in the range (0.0, 1.0]. Got 1 instead.\" Both readings of the "
   "column were checked (int: 1 rejected; float: 2.0 and 3.0 rejected), so no reading makes the "
   "row admissible; through GridSearchCV with error_score='raise' the whole printed grid aborts, "
   "and without raising, 180 of 540 fits fail (checks/C12_grid_admissibility.py). Independently of "
   "the API the value is void mathematically: a node of one sample admits no two-way split, so "
   "thresholds 1 and 2 define the same estimator. Refutation basis is python - a machine-checked "
   "execution of the library the paper used - rather than Lean, since admissibility is an API "
   "property and not a theorem. Severity minor: the selected model uses min_samples_split = 2, so "
   "the inadmissible grid point did not propagate into the reported results."),

 "C13": ("REFUTED", True, 0.93, "critical", "Cross-statement inconsistency", "python",
   ["adversary", "python"],
   "Four of the abstract's six headline statistics contradict the body of the paper: MLR R^2 0.83 "
   "vs 0.69 (l. 114), MLR test RMSE 0.27 vs 0.56 (l. 114), ANN R^2 0.92 vs 0.89 (l. 122), ANN "
   "test RMSE 0.09 vs 0.05 (l. 140). Only the random-forest pair (0.82, 0.18) agrees. The "
   "comparison is of printed literals and needs no data; it is machine-checked in "
   "checks/C13_abstract_vs_body.py. The differences run from 0.03 to 0.29, far outside any shared "
   "two-decimal rounding, and the MLR test RMSE differs by a factor of 2.07. The discussion at "
   "l. 160 independently repeats the body's ANN pair, so the abstract is the outlier twice over, "
   "and the abstract's own ranking (MLR 0.83 > RF 0.82) reverses the body's. Two adversary batches "
   "found, independently, that the reported training pairs for MLR and RF imply disjoint intervals "
   "for the training-response standard deviation under the standard definition of R^2 - further "
   "circumstantial support for the reading that two different model runs were reported; that "
   "computation is adjudicated on its own merits under C23, where it does not survive. Critical "
   "because the abstract is what a reader takes away and none of its headline evidence for the "
   "paper's central methodological claim is the evidence the paper actually obtained. Note that "
   "the paper's downstream choice of the ANN as best model holds under either number set, so the "
   "conclusion is not undermined - the reported evidence for it is."),

 "C14": ("REVIEWED_OK", False, 0.55, None, None, "informal", ["adversary"],
   "The inference survives, at the adversary's low confidence of 0.55. Its pairwise half is "
   "provably insufficient - the adversary built a five-descriptor witness with maximum pairwise "
   "|r| of 0.5 and all VIFs infinite (checks/C14_pairwise_vs_vif.py), so correlations below 0.7 do "
   "not exclude multicollinearity - but the paper does not rest on that half alone: it also "
   "invokes VIF < 10, which is the standard criterion and does bound joint collinearity. No "
   "defect established. Recorded without findings: 'could not lead to problems in model "
   "interpretation and stability' overstates what VIF < 10 licenses; 'The correlation matrix "
   "between the two descriptors is less than 0.7' compares a matrix to a number and leaves 'the "
   "two descriptors' undefined among five; and Table S3, which holds both threshold claims, is "
   "absent from this reconstruction, so neither can be checked against data. The undefined "
   "referent of the R^2 inside Eq. (3) is carried under C03."),

 "C15": ("REVIEWED_ERROR", True, 0.70, "minor", "Invalid inference", "informal", ["adversary"],
   "'The analysis revealed an RMSE of 0.35, which demonstrates good predictive performance' "
   "(l. 136) does not follow from the paper's own numbers. 0.35 is seven times the ANN test RMSE "
   "the paper reports (0.05), worse than the random-forest test RMSE (0.18) that the ANN was "
   "preferred over, and worse even than the abstract's discarded MLR figure (0.27). The external "
   "set therefore documents degradation, not demonstration, and the paper states no criterion "
   "under which 0.35 counts as good. Compounding it, an RMSE over n = 3 compounds carries "
   "essentially no statistical weight, and no applicability-domain analysis accompanies the "
   "prediction. Severity minor and confidence the adversary's 0.70: the defect is in the "
   "inference drawn, not in the number, and 'good' is not quantified anywhere, so a reader is not "
   "misled about a computed value."),

 "C16": ("REVIEWED_OK", False, 0.65, None, None, "informal", ["adversary"],
   "Against the body's own six numbers the ANN is verifiably both argmax R^2 (0.89 vs 0.82, 0.69) "
   "and argmin test RMSE (0.05 vs 0.18, 0.56), so the comparative claim is correct as stated and "
   "no defect is established (adversary confidence 0.65, adopted). The conflict with the "
   "abstract's figures belongs to C13 and the shared-training-set tension to C23. Recorded "
   "without findings: selecting a model by lowest RMSE on a 6-compound test set is selection on "
   "noise, and 'the performance of this model was accurate' does not follow from being the best "
   "of three. The ordering is also robust to the Eq. (4) defect, since all three models are "
   "scored by the same formula."),

 "C17": ("REVIEWED_OK", False, 0.70, None, None, "informal", ["adversary"],
   "'The most potent inhibitor is P8 that caused reduction of enzymatic activity to 64.5%' is a "
   "comparison within the seven compounds tested, and l. 154 itself calls the activity 'modest', "
   "so the sentence as written is defensible and no defect is established at the adversary's 0.70. "
   "Recorded without a finding, though it is the weakest link in the paper's validation: a "
   "reduction to 64.5% of the uninhibited rate is only about 35% inhibition at 100 micromolar, "
   "from which the adversary computes an apparent IC50 of roughly 182 micromolar - two to three "
   "orders of magnitude weaker than the sub-micromolar training compounds, and no IC50 is reported "
   "for P8 at all, so the central experimental test of the ANN's predictions is a single-"
   "concentration percentage. The overstatement lives not here but in the abstract ('a good "
   "potential candidate', l. 7) and the conclusion ('notable inhibitory ... activity', l. 166); "
   "both are qualitative, which is why they stay below the reporting bar."),

 "C18": ("REVIEWED_ERROR", True, 0.88, "minor", "Misapplied result / mis-citation", "informal",
   ["adversary", "citation"],
   "'Cytotoxic (CC50) tests were evaluated according to the previous description36' (l. 100) cites "
   "reference 36, which is Saptoro, Tade and Vuthaluru on a modified Kennard-Stone algorithm for "
   "optimal division of data (l. 221) - a data-splitting paper with no cytotoxicity protocol in "
   "it. The adversary verified the mapping against the paper's own reference list and confirmed "
   "the numbering is the paper's and is used correctly elsewhere, so this is a genuine "
   "mis-citation and not an artefact of the reconstruction; reference 36 is correctly cited for "
   "Kennard-Stone at l. 25. The CC50 protocol is therefore uncited. Severity minor: the protocol "
   "is described in enough detail at l. 100 to stand without the citation. Recorded without "
   "separate findings: a 500 micromolar stock twofold-diluted to 8 concentrations spans 3.9-500 "
   "micromolar, so 'not observed ... in any tested concentrations to 100 uM' silently drops the "
   "125-500 micromolar points; P12, with CC50 51.58 micromolar, was nonetheless tested for "
   "antiviral efficacy at cytotoxic concentrations, so its 1-2 log TCID50 reduction may be "
   "cytotoxicity rather than antiviral activity; and the inverted dose-response at higher "
   "concentrations is attributed to solubility with no solubility measurement. The second "
   "mis-citation the adversary found while here, reference 43 at l. 47, is reported under C21."),

 "C19": ("NOT_FORMALIZABLE", False, 0.0, None, None, "informal", ["adversary"],
   "Both sides of 'the pIC50 values (Table S8) were all within the range of the data set shown in "
   "Fig. 5' are supplementary or figure content absent from this markdown reconstruction, so the "
   "adversary returned CANNOT_REVIEW at 0.35 and no verdict is reachable. Unverifiable by "
   "construction, not an error; reference 34 was checked and is correctly cited. Recorded without "
   "a finding: a prediction landing inside the training response range is weak evidence at best - "
   "a network trained on 21 points will almost always interpolate within range - and no "
   "applicability-domain analysis (leverage or Williams plot) is given for the thirteen new "
   "descriptor vectors. The inherited pIC50 scale contradiction is carried under C01, and the "
   "subsequent assay result that sits badly with these predictions under C17."),

 "C20": ("REVIEWED_ERROR", True, 0.70, "minor", "Incommensurable units / unsupported precision",
   "informal", ["adversary", "python"],
   "The reported '-16.15 kcal/mol' at the global minimum state is attached to a free-energy "
   "landscape computed in k_B T, but is itself a LigandScout 4.4.6 scoring-function value (l. 110), "
   "not the depth of that landscape: the two come from different methods and are not "
   "commensurable, so the number does not quantify the minimum it is quoted for. The adversary "
   "also checked it against the paper's own experiment (checks/C20_energy_units.py): -16.15 "
   "kcal/mol implies a Kd of about 1.7 picomolar at 300 K, against about -5.1 kcal/mol implied by "
   "the paper's own P8 assay - a gap of 11 kcal/mol, eight orders of magnitude in affinity. "
   "Quoting a scoring-function output to four significant figures with no uncertainty is "
   "unwarranted precision. Severity minor and confidence the adversary's 0.70, because the "
   "binding-mode conclusions the section actually draws are qualitative (chalcogen bond to C145, "
   "pi-donor hydrogen bond to N142, alkyl-pi contacts with M49/M165) and do not depend on the "
   "number. Recorded without separate findings: 'global minimum state' is asserted from the lowest "
   "basin of a finite enhanced-sampling run; only replication #1 of ten is analysed, with no "
   "inter-replication agreement statistic, although ten were run 'to ensure reliable results'; no "
   "MSM lag-time or implied-timescale validation is given; a classical force field cannot describe "
   "the covalent Se-S bond formation that is ebselen's known mechanism, so a non-covalent "
   "free-energy profile cannot capture the binding it is used to explain; and the conclusion at "
   "l. 166 presents a cited property of a different inhibitor class as though it were a result of "
   "this work. Whether the landscape is pooled over ten trajectories or computed per replication "
   "is adjudicated separately under C22."),

 "C21": ("REVIEWED_ERROR", True, 0.85, "minor", "Misapplied result / mis-citation", "informal",
   ["adversary", "citation"],
   "Line 47 attributes the ANN's hidden-layer and node design to reference 43, which is Bullen, "
   "Davis and Looney on quantification of infectious SARS-CoV-2 by the 50% tissue-culture "
   "infectious dose endpoint dilution assay (l. 235) - a virology protocol with nothing to say "
   "about neural-network architecture. A fresh adversary batch pinned the numbering as the paper's "
   "own rather than a reconstruction shift, by checking that refs. 40/41, 42, 44/45 and 57 each "
   "match their own in-text contexts and that reference 43 is cited correctly at l. 104 for "
   "exactly its TCID50 subject matter (checks/C21_C22_quotes_and_refmap.py), which rules out a "
   "global off-by-k. The consequence is that the only architectural choice the paper justifies by "
   "citation is in fact uncited. Severity minor: nothing numerical depends on it, since the "
   "architecture and the grid come from Table 1(b) and l. 122. Counted once, here, rather than "
   "also under C18, which owns the separate reference-36 mis-citation at l. 100."),

 "C22": ("REVIEWED_OK", False, 0.65, None, None, "informal", ["adversary"],
   "The apparent conflict between l. 110 ('All 10 LB-PaCS-MD trajectories were used to calculate "
   "the free-energy profile') and l. 158 ('The 2D free-energy profile (2D-FEL) for each "
   "replication') dissolves under a distributive reading of l. 110 - that no replication was "
   "discarded, with one landscape computed per replication - and the adversary gives three textual "
   "reasons to prefer it: l. 110's 'plotted' takes the distances as its object and so fixes the "
   "axes rather than the number of landscapes; l. 106 makes the replication the unit of the "
   "protocol; and l. 158 speaks of trajectories plural within a single replication (100 cycles x 5 "
   "snapshots), which is what makes per-replication MSM estimation well posed. No quantity is "
   "computed twice with conflicting values, and the one number taken from the landscape is "
   "attributed consistently to replication #1. No defect established, at confidence 0.65. This "
   "claim was added to the inventory after the first adversarial sweep, on the suggestion of the "
   "batch that reviewed the LB-PaCS-MD section, and was reviewed by a fresh agent. The residual "
   "weakness - ten replications run 'to ensure reliable results' with no inter-replication "
   "agreement statistic or error bar reported - is logged as a gap under C20, and Figs. 7A/7B, "
   "which would settle it, are base64 payloads that were not opened."),

 "C23": ("REVIEWED_OK", False, 0.55, None, None, "informal", ["adversary", "python"],
   "Not a reportable finding, and this is the claim where the pipeline came closest to a false "
   "positive. Under the standard R^2 = 1 - SSres/SStot with RMSE = sqrt(SSres/n) and n = 21, the "
   "three reported training pairs pin the training-response standard deviation to MLR [0.2762, "
   "0.2988], RF [0.3139, 0.3466] and ANN [0.2801, 0.3240] after honest propagation of the +/-0.005 "
   "rounding on every printed decimal: RF and ANN overlap, MLR is disjoint from RF, and the "
   "three-way intersection is empty. Two adversary batches computed this independently and each "
   "declined to flag it; a third, given the computation and asked to reach its own verdict, "
   "re-derived identical intervals and also declined, on substance "
   "(checks/C23_shared_trainset_sd_intervals.py). The decisive reasons: the gap is only 5.1% in "
   "standard deviation, and it closes exactly if MLR's printed 0.69 is Materials Studio's "
   "*adjusted* R^2 at p = 5, which raises raw R^2 to [0.7638, 0.7712] and MLR's interval to "
   "[0.3189, 0.3450], overlapping RF and ANN on [0.3189, 0.3240] - one training vector of standard "
   "deviation about 0.32 fits all three. And under the paper's own Eq. (4) definition the non-OLS "
   "RF and ANN pairs constrain nothing at all: explicit 21-point witnesses were built with Eq. (4) "
   "R^2 = 0.8200 and RMSE = 0.1400 at standard deviations of 0.2874, 0.3300 and 0.5000 alike. The "
   "RMSE-denominator confound was quantified rather than merely named, and points the wrong way: "
   "closing the gap that way would need a denominator of at least 23.18, exceeding n = 21. "
   "Convicting would require three things at once - the standard R^2 for the non-OLS fits, a raw "
   "rather than adjusted R^2 for MLR, and a common denominator - and only the last is defensible "
   "from the text. Not an ASSUMPTION_GAP either: the uniformity needed to convict is exactly what "
   "assumptions.md already records as something the paper never asserts. It does corroborate C13, "
   "which stands on its own: the abstract's MLR 0.83 with RMSE 0.16 gives [0.3705, 0.4062], 14.3% "
   "further from RF and ANN, and no adjusted-R^2 reading bridges 0.69 to 0.83 at p = 5."),
}

DEV = {
 "C02": ["hvx : 0 < var x and hvy : 0 < var y made explicit (implicit in Eq. (2) dividing by sqrt(Vx*Vy)); without them Lean's x/0 = 0 would make the bound hold vacuously",
         "hn : 0 < n made explicit (implicit in there being a sample)",
         "population covariance convention (divisor n); the divisors cancel in the ratio, so the claim is insensitive to it"],
 "C03": ["0 <= R2 and R2 < 1 made explicit (implicit in Eq. (3) dividing by 1 - R^2); without R2 < 1, Lean's 1/0 = 0 would give vif 1 = 0",
         "the conjunction is mildly padded - conjunct 1 follows from conjuncts 2 and 3 - but every conjunct is true on the stated domain, so there is no false-refutation risk"],
 "C04": ["hn : 0 < n and 0 < sum (y_exp - ybar)^2 made explicit (implicit in Eq. (4))",
         "ybar read as the mean of y_exp; the paper says only 'the mean values' (l. 65). This is the reading most favourable to the paper",
         "the OLS orthogonality identity was deliberately NOT assumed: assuming it would have been an EXCESS hypothesis, since the paper states Eq. (4) unconditionally",
         "the frozen docstring's claim that the paper applies Eq. (4) to test-set predictions is incorrect and was corrected in claims.json; every reported R^2 is a training-set R^2"],
 "C05": ["hn : 0 < n and 0 < sum (y_exp - ybar)^2 made explicit (implicit in Eq. (4))",
         "ybar read as the mean of y_exp, as in C04",
         "the [0,1] bound is an implicit presupposition of the paper, not a verbatim assertion; it is carried by the name 'R-Squared', the conventional 0.6 QSAR level and the four reported values",
         "same root defect as C04; scored at minor severity so it is not double counted"],
 "C06": ["hn : 0 < n made explicit for the second conjunct (implicit in Eq. (5) dividing by n); the n = 0 case is in fact harmless under Lean's 0/0 = 0, since both sides then hold vacuously",
         "the first conjunct is stated without hn, since Real.sqrt is non-negative unconditionally"],
}

CHECKS = {
 "C01": ["checks/C01_pic50_scale.py"],
 "C02": ["checks/C02_C03_C06_sanity.py"],
 "C03": ["checks/C02_C03_C06_sanity.py", "checks/C14_pairwise_vs_vif.py"],
 "C04": ["checks/C04_C05_r2_eq4.py"],
 "C05": ["checks/C04_C05_r2_eq4.py"],
 "C06": ["checks/C02_C03_C06_sanity.py"],
 "C08": ["checks/C08_scale_and_R2_RMSE_consistency.py"],
 "C12": ["checks/C12_grid_admissibility.py"],
 "C13": ["checks/C13_abstract_vs_body.py"],
 "C14": ["checks/C14_pairwise_vs_vif.py"],
 "C15": ["checks/C15_C19_pic50_scale.py"],
 "C16": ["checks/C16_model_stats_consistency.py"],
 "C18": ["checks/C18_dilution_series.py"],
 "C19": ["checks/C15_C19_pic50_scale.py"],
 "C20": ["checks/C20_energy_units.py"],
 "C21": ["checks/C21_C22_quotes_and_refmap.py"],
 "C22": ["checks/C21_C22_quotes_and_refmap.py"],
 "C23": ["checks/C23_shared_trainset_sd_intervals.py"],
}

MISSING_HYP = {
 "C04": "The predictions must come from an in-sample least-squares fit with an intercept, so "
        "that sum (y_pred - ybar)^2 + sum (y_exp - y_pred)^2 = sum (y_exp - ybar)^2 (ANOVA "
        "orthogonality). The paper states this nowhere, and it fails for its own random-forest "
        "and neural-network fits, which are not least-squares projections.",
}

claims = json.load(io.open(os.path.join(AUDIT, "claims.json"), encoding="utf-8"))["claims"]
order = [c["claim_id"] for c in claims]

verdicts = []
for cid in order:
    status, err, conf, sev, cat, basis, chans, reasoning = D[cid]
    adv = ADV.get(cid)
    verdicts.append({
        "claim_id": cid,
        "audit_status": status,
        "error_detected": err,
        "confidence": conf,
        "severity": sev,
        "category": cat,
        "exact_quote": (adv or {}).get("exact_quote") if err else None,
        "evidence": (adv or {}).get("evidence") or (adv or {}).get("analysis") or "",
        "reasoning": reasoning,
        "channels": chans,
        "refutation_basis": basis,
        "missing_hypothesis": MISSING_HYP.get(cid),
        "deviations": DEV.get(cid, []),
        "checks": CHECKS.get(cid, []),
        "informal_review": adv,
    })

SUMMARY = (
 "This is an experimental QSAR / machine-learning / molecular-dynamics paper on ebselen and "
 "ebsulfur derivatives as SARS-CoV-2 main-protease inhibitors. It states no theorem, lemma or "
 "proposition; its entire mathematical content is the five defining equations of its "
 "'Model evaluation statistical terms' section, the fitted MLR equation, the reported model "
 "statistics, the hyperparameter grids and the free-energy/scoring numbers. Twenty-three atomic "
 "claims were extracted; five were formalisable and were frozen as one-statement Lean files, "
 "each independently audited for faithfulness before any proof search, and all five were settled "
 "mechanically on the first proof cycle.\n\n"
 "What Lean settled. Equations (2) correlation coefficient, (3) variance inflation factor and "
 "(5) RMSE are correct, and the properties the paper asserts of them are PROVED. Equation (4) is "
 "REFUTED twice over: it is the explained-variance ratio SSreg/SStot, not the coefficient of "
 "determination that the name 'R-Squared' denotes and that the paper reports and tests against "
 "0.6 (C04, witness n = 2, y_exp = (0,1), y_pred = (0,0): Eq. (4) returns 1 where the true R^2 is "
 "-1), and it is not confined to [0,1], so the 0.6 threshold is not a criterion on the scale the "
 "paper assumes (C05, witness y_pred = (0,2): Eq. (4) returns 5). Both refutations rest on "
 "statements an independent auditor found faithful, and the auditor was asked specifically "
 "whether the unrestricted quantification over prediction vectors was fair or whether the honest "
 "outcome was a mere assumption gap: it found the former, because the paper applies this one "
 "definition to its random-forest and neural-network fits, which are not least-squares "
 "projections, so the identity Eq. (4) silently needs fails for two of the paper's three models "
 "even on the training set. This is the paper's most serious mathematical defect: every R^2 it "
 "reports is computed by a formula that is not R^2.\n\n"
 "What Lean could not settle. Everything else. Fourteen claims are experimental measurements, "
 "fitted-model outputs, citations or modelling descriptions with no formal content, and two more "
 "(C08, C19) depend entirely on supplementary tables and figures that are absent from this "
 "markdown reconstruction and are therefore unverifiable by construction rather than erroneous. "
 "These were settled by adversarial informal review with Python support.\n\n"
 "What the informal channel found. Two further defects of critical severity. Equation (1) defines "
 "pIC50 as 1/IC50(M), omitting the logarithm of the conventional definition; the result is "
 "incompatible by five to nine orders of magnitude with the paper's own Eq. (6), its stated "
 "residuals below 1 and every RMSE it reports, so Eq. (1) does not describe the quantity the paper "
 "models (C01, refuted computationally rather than in Lean, since a definition cannot be refuted "
 "in isolation). And four of the abstract's six headline statistics contradict the body - MLR R^2 "
 "0.83 vs 0.69, MLR test RMSE 0.27 vs 0.56, ANN R^2 0.92 vs 0.89, ANN test RMSE 0.09 vs 0.05, "
 "with only the random-forest pair agreeing and the discussion siding with the body (C13). Seven "
 "minor findings concern an internally contradictory description of Gini importance, three "
 "mutually inconsistent accounts of the random-forest search space, an inadmissible "
 "min_samples_split = 1 in the printed grid (verified by running the scikit-learn version the "
 "paper cites), an external-validation RMSE of 0.35 presented as demonstrating good performance "
 "when it is seven times the model's own test RMSE, two verified mis-citations, and a binding "
 "energy quoted in kcal/mol from a scoring function but attached to a free-energy landscape in "
 "k_B T.\n\n"
 "Where the channels disagreed, and a near-miss. Lean and the adversary agreed on all five "
 "formalised claims - the adversary predicted PROVE for C02, C03, C06 and REFUTE for C04, C05, "
 "and Lean returned exactly that - so no precedence rule had to be invoked. The one place the "
 "pipeline nearly produced a false finding is C23: the reported training statistics for MLR and "
 "RF imply disjoint intervals for the training-response standard deviation under the standard "
 "definition of R^2, which looks like a hard arithmetic contradiction. Three adversary agents "
 "computed it independently and all three declined to flag it, because the 5.1% gap closes "
 "exactly if the MLR figure is Materials Studio's adjusted R^2, and because under the paper's own "
 "Eq. (4) the non-OLS pairs constrain nothing at all. It is recorded as corroboration for C13 and "
 "not as a finding. Two claims (C21, C22) were added to the inventory after the first adversarial "
 "sweep on the reviewers' suggestion and were reviewed by a fresh agent.\n\n"
 "Verdict. CRITICAL_ERRORS. Three critical findings, of which one (Eq. (4)) is machine-checked in "
 "Lean on an independently audited statement. None of the three overturns the paper's qualitative "
 "conclusion that the neural network is the best of its three models and that P8 merits follow-up "
 "- that ordering survives under either set of reported numbers - but the statistical apparatus "
 "the paper uses to establish its results is wrong in its definition of R^2, wrong in its "
 "definition of the response variable, and inconsistently reported between abstract and body."
)

out = {
 "verdicts": verdicts,
 "verdict": "CRITICAL_ERRORS",
 "verdict_confidence": 0.93,
 "summary": SUMMARY,
}
io.open(os.path.join(AUDIT, "verdicts.json"), "w", encoding="utf-8").write(
    json.dumps(out, ensure_ascii=False, indent=2) + "\n")

from collections import Counter
print("verdicts:", len(verdicts))
print(Counter(v["audit_status"] for v in verdicts))
print("findings >=0.7:", sorted(v["claim_id"] for v in verdicts
                                if v["error_detected"] and v["confidence"] >= 0.7))
missing = [v["claim_id"] for v in verdicts if v["informal_review"] is None]
print("no adversary review:", missing)
