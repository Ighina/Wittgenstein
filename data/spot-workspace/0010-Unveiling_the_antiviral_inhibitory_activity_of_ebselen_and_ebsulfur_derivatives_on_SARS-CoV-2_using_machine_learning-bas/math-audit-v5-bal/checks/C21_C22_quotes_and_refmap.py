# C21/C22: pull the exact unicode substrings out of paper.md and check that the
# reference numbering around 43 is NOT globally offset (i.e. 43 really is the
# TCID50 protocol chapter, so the l.47 superscript cannot be an indexing shift).
import re

P = (r"C:\Users\Iacopo\Documents\Github\Wittgenstein\data\spot-workspace"
     r"\0010-Unveiling_the_antiviral_inhibitory_activity_of_ebselen_and_ebsulfur"
     r"_derivatives_on_SARS-CoV-2_using_machine_learning-bas\paper.md")
src = open(P, encoding="utf-8").read()
lines = src.split("\n")

print("--- candidate exact_quotes (must be substrings of paper.md) ---")
cands = {
    "C21 l.47 tail": "the number of nodes and layers in the hidden layers\u2074\u00b3",
    "C21 l.104 correct use": "TCID\u2085\u2080/ml analysis\u2074\u00b3,\u2075\u2077",
    "C22 l.110 methods": "All 10 LB-PaCS-MD trajectories were used to calculate the free-energy profile",
    "C22 l.158 results": "The 2D free-energy profile (2D-FEL) for each replication",
    "C23 l.122 RF pair": "R\u00b2 of the training set = 0.82; RMSE of the training set = 0.14",
}
for k, q in cands.items():
    print(f"  {k!r:28s} substring? {q in src}")

print("\n--- reference-numbering sanity: citation context vs. reference text ---")
refs = {}
for ln in lines:
    m = re.match(r"^(\d{1,3})\.\s+(.{0,110})", ln.strip())
    if m:
        refs.setdefault(int(m.group(1)), m.group(2))
for i in (40, 41, 42, 43, 44, 45, 46, 57):
    print(f"  [{i}] {refs.get(i, '<<ABSENT>>')}")
print("  highest numbered reference present:", max(refs))

print("\n--- where each of 42,43,44/45 is cited in the body ---")
for sup, plain in [("\u2074\u00b2", "42"), ("\u2074\u00b3", "43"),
                   ("44,\u2074\u2075", "44,45")]:
    for i, ln in enumerate(lines, 1):
        if sup in ln and len(ln) < 4000:
            j = ln.index(sup)
            print(f"  [{plain}] cited l.{i}: ...{ln[max(0,j-95):j+len(sup)]}")
