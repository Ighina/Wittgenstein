"""C26: Lemma 4.8 bound with l = 2, qn(H) = 6 (l. 383, 387).
C31: queue count of Theorem 4.9 (l. 391, 428) and Theorem 1.7 (l. 79)."""
l, qnH = 2, 6
c26 = 3 * l * qnH + (3 * l) // 2
print("C26: 3*l*qn(H) + floor(3l/2) =", c26, "| paper says 39 ->", c26 == 39)

intra_bag = ["Q_b^l", "Q_b^i"]
inter = [f"{X}^{a}_{h}" for X in "LFR" for a in "sl" for h in range(1, 7)]
total = len(intra_bag) + len(inter)
intra_layer = [q for q in inter if q.startswith("L")] + ["Q_b^l"]
print("C31: total queues =", total, "| paper 38 ->", total == 38)
print("C31: intra-layer queues |L u Q_b^l| =", len(intra_layer), "| paper 13 ->", len(intra_layer) == 13)
print("Thm 1.7: 38 - 13 =", total - len(intra_layer), "| paper 25 ->", total - len(intra_layer) == 25)
print("Improvement over Lemma 4.8: intra-bag queues 2 vs floor(3l/2) =", (3 * l) // 2)
