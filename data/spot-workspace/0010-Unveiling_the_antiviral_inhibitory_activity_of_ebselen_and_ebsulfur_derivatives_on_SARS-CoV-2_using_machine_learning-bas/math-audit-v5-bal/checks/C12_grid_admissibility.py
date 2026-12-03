# C12 - Table 1 hyperparameter grids: is every printed value an admissible
# scikit-learn parameter value?  The paper says the grid search was run with
# "the Grid-Search CV of Scikit-learn" (l. 49), so admissibility is decided by
# the scikit-learn API constraints.
import numpy as np
import sklearn
from sklearn.ensemble import RandomForestRegressor
from sklearn.neural_network import MLPRegressor
from sklearn.model_selection import GridSearchCV

print("scikit-learn", sklearn.__version__)

rng = np.random.default_rng(0)
X = rng.normal(size=(21, 4))        # 21 training compounds, 4 descriptors
y = rng.normal(size=21)

print("\n--- Table 1(a): RF grid, value by value ---")
grid_a = {
    "n_estimators":      [30, 50, 70, 90],
    "max_depth":         [8, 9, 10, 11, 12],
    "min_samples_split": [1, 2, 3],
    "min_samples_leaf":  [1, 2, 3],
}
for name, vals in grid_a.items():
    for v in vals:
        kw = {"n_estimators": 5, "random_state": 0}
        kw[name] = v
        try:
            RandomForestRegressor(**kw).fit(X, y)
            print(f"  OK       {name} = {v!r}")
        except Exception as e:
            print(f"  REJECTED {name} = {v!r}: {type(e).__name__}: "
                  f"{str(e).splitlines()[0]}")

print("\n--- the whole Table 1(a) grid through GridSearchCV, error_score='raise' ---")
try:
    GridSearchCV(RandomForestRegressor(random_state=0), grid_a, cv=3,
                 error_score="raise").fit(X, y)
    print("  grid accepted")
except Exception as e:
    print(f"  grid REJECTED: {type(e).__name__}: {str(e).splitlines()[0]}")

print("\n--- both readings of the column '1, 2, 3' ---")
print("  int reading (counts):")
for v in (1, 2, 3):
    try:
        RandomForestRegressor(min_samples_split=v, n_estimators=5,
                              random_state=0).fit(X, y)
        print(f"    OK       min_samples_split = {v!r}")
    except Exception as e:
        print(f"    REJECTED min_samples_split = {v!r}: "
              f"{str(e).splitlines()[0]}")
print("  float reading (fractions of n):")
for v in (1.0, 2.0, 3.0):
    try:
        RandomForestRegressor(min_samples_split=v, n_estimators=5,
                              random_state=0).fit(X, y)
        print(f"    OK       min_samples_split = {v!r}")
    except Exception as e:
        print(f"    REJECTED min_samples_split = {v!r}: "
              f"{str(e).splitlines()[0]}")
print("  -> under EITHER reading the printed column contains an inadmissible")
print("     value: int 1 is rejected, floats 2.0 and 3.0 are rejected.")

print("\n--- Table 1(b): ANN grid, value by value ---")
hidden = [1, 2, 3]
neurons = [2, 3, 4, 5, 6, 7, 8]
for h in hidden:
    for k in neurons:
        try:
            MLPRegressor(hidden_layer_sizes=tuple([k] * h), max_iter=5,
                         random_state=0).fit(X, y)
        except Exception as e:
            if "Converg" not in type(e).__name__:
                print(f"  REJECTED layers={h} neurons={k}: {e}")
print("  all (hidden layers, neurons) combinations accepted")
for lr in (0.01, 0.05, 0.1):
    MLPRegressor(learning_rate_init=lr, max_iter=5, random_state=0).fit(X, y)
print("  learning_rate_init in {0.01, 0.05, 0.1} accepted")
for bs in (1, 3, 7):
    MLPRegressor(batch_size=bs, max_iter=5, random_state=0).fit(X, y)
print("  batch_size in {1, 3, 7} accepted")

print("\n--- the reported best RF setting vs. the printed grid ---")
best = {"max_depth": 10, "max_features": 4,
        "min_samples_leaf": 2, "min_samples_split": 2, "n_estimators": 30}
for k, v in best.items():
    if k in grid_a:
        print(f"  {k} = {v}: in grid {grid_a[k]} -> {v in grid_a[k]}")
    else:
        print(f"  {k} = {v}: NO ROW for '{k}' in Table 1(a) -> not searched")
print("  Table 1(a) rows:", list(grid_a))
print("  text l. 45 names the four varied RF parameters as:",
      ["max feature", "min_sample_leaf", "min_samples_split", "n_estimators"])
print("  -> 'max depth' is in the table but not in the text's list of four;")
print("  -> 'max feature' is in the text's list and in the reported optimum,")
print("     but has no row in Table 1(a).")
