# Lemma 3.3 proof step: i maximal, then j maximal with (i,j) in R  =>  (i,j) is the only R-pair (a,b), a>=i, b>=j.
# Also: with BFS layering (|a-b|<=1 for edges) and vertical paths, G' = suffixes is a tree (no other edges).
import itertools
cnt = 0
for n in range(1, 5):
    pairs = [(a, b) for a in range(n) for b in range(n)]
    for mask in range(1, 1 << len(pairs)):
        R = [p for k, p in enumerate(pairs) if mask >> k & 1]
        i = max(a for a, _ in R); j = max(b for a, b in R if a == i)
        assert [(a, b) for a, b in R if a >= i and b >= j] == [(i, j)]
        cnt += 1
print("relations checked:", cnt, "-- uniqueness holds")
