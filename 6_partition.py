# Partition algorithm for frequent itemsets (no sklearn / pandas)
# Idea: any globally frequent itemset must be locally frequent in at least ONE partition.
from itertools import combinations
import math

transactions = [
    {"ANN", "CC", "TC", "CG"}, {"CC", "D", "CG"}, {"ANN", "CC", "TC", "CG"},
    {"ANN", "CC", "D", "CG"}, {"ANN", "CC", "D", "TC", "CG"}, {"CC", "D", "TC"},
]
min_sup_pct = 0.5          # 50% of 6 transactions = 3
n_parts = 2

def local_frequent(part, min_count):       # plain Apriori on one partition
    def sup(s): return sum(1 for t in part if s <= t)
    items = sorted({i for t in part for i in t})
    Lk = [frozenset([i]) for i in items if sup(frozenset([i])) >= min_count]
    out, k = set(), 1
    while Lk:
        out |= set(Lk); Lset = set(Lk)
        c = {a | b for a in Lk for b in Lk if len(a | b) == k + 1}
        c = [x for x in c if all(frozenset(s) in Lset for s in combinations(x, k))]
        Lk = [x for x in c if sup(x) >= min_count]; k += 1
    return out

n = len(transactions)
size = math.ceil(n / n_parts)
parts = [transactions[i:i + size] for i in range(0, n, size)]

# PHASE 1 (scan 1): local frequent itemsets of every partition
global_candidates = set()
for i, part in enumerate(parts, 1):
    local_min = math.ceil(min_sup_pct * len(part))
    lf = local_frequent(part, local_min)
    print("Partition %d (%d transactions, local min count=%d): %d local frequent itemsets"
          % (i, len(part), local_min, len(lf)))
    global_candidates |= lf
print("Global candidates (union):", len(global_candidates))

# PHASE 2 (scan 2): count the candidates over the WHOLE database
min_count = math.ceil(min_sup_pct * n)
result = {}
for c in global_candidates:
    s = sum(1 for t in transactions if c <= t)
    if s >= min_count: result[c] = s
print("\nGlobal frequent itemsets (min count = %d): %d" % (min_count, len(result)))
for s in sorted(result, key=lambda x: (len(x), sorted(x))):
    print("  ", sorted(s), result[s])
