# Remark 1.4: Zhe^S(A/K_n) subset Sha(A/K_n)[p^inf] only gives e_n <= mu1*p^n + c.
# With mu = 0, lambda = 1 (e_n = n) and mu1 = 1, c = 0 the bound holds for all n, so lambda = 0 is not forced.
p = 3
print(all(n <= 1*p**n + 0 for n in range(0, 60)), "-> e_n = n satisfies e_n <= p^n for n = 0..59")
