# Verify that every exact_quote used in adversary_B.json is a
# character-for-character substring of paper.md.
import json
import pathlib

PAPER = pathlib.Path(
    r"C:\Users\Iacopo\Documents\Github\Wittgenstein\data\spot-workspace"
    r"\0010-Unveiling_the_antiviral_inhibitory_activity_of_ebselen_and_"
    r"ebsulfur_derivatives_on_SARS-CoV-2_using_machine_learning-bas\paper.md")
text = PAPER.read_text(encoding="utf-8")

OUT = pathlib.Path(__file__).resolve().parent.parent / "audit" / "adversary_B.json"
if OUT.exists():
    data = json.loads(OUT.read_text(encoding="utf-8"))
    for rv in data["reviews"]:
        q = rv.get("exact_quote")
        if q is None:
            print(f"{rv['claim_id']}: exact_quote = null")
        else:
            print(f"{rv['claim_id']}: substring of paper.md -> {q in text}")
else:
    print("adversary_B.json not written yet; checking candidate quotes")
    cands = [
        "the R² values of MLR, RF, and ANN models for the training set were "
        "0.83, 0.82, and 0.92, respectively. The RMSE values of the test were "
        "considered for model evaluation, and the results were 0.27, 0.18, and "
        "0.09 for MLR, RF, and ANN models, respectively.",
        "| Min samples split             | 1, 2, 3                      |",
        "The best RF model was constructed by conditions consisting of a max "
        "depth of 10, a max feature of 4, a min_sample_leaf of 2, and a "
        "min_samples_split of 2.",
        "varying four parameters: (1) Max feature is the maximum number of "
        "features considered for splitting a node.",
        "The optimized hyperparameter of the RF model is shown in Table 1(a).",
        "R² of the training set = 0.69, RMSE of the training set = 0.16, and "
        "RMSE of the test set = 0.56",
        "R² of 0.89 for the training set, RMSE of 0.10 for the training",
        "the five hyperparameters of the ANN model are examined, is presented "
        "in Table 1(b)",
    ]
    for c in cands:
        print(f"{c in text}  <<{c[:70]}...>>")
