# Apriori from scratch (no sklearn / pandas / mlxtend)
from itertools import combinations

transactions = [
    {"ANN", "CC", "TC", "CG"}, {"CC", "D", "CG"}, {"ANN", "CC", "TC", "CG"},
    {"ANN", "CC", "D", "CG"}, {"ANN", "CC", "D", "TC", "CG"}, {"CC", "D", "TC"},
]
min_sup = 3        # minimum support COUNT
min_conf = 0.7     # minimum confidence for rules

def support(itemset):
    return sum(1 for t in transactions if itemset <= t)

def apriori():
    items = sorted({i for t in transactions for i in t})
    Lk = [frozenset([i]) for i in items if support(frozenset([i])) >= min_sup]
    frequent, k = {}, 1
    while Lk:
        print("L%d:" % k, {tuple(sorted(s)): support(s) for s in Lk})
        for s in Lk: frequent[s] = support(s)
        Lset = set(Lk)
        # JOIN step: union of two k-itemsets that gives a (k+1)-itemset
        cands = {a | b for a in Lk for b in Lk if len(a | b) == k + 1}
        # PRUNE step: every k-subset must be frequent
        cands = [c for c in cands if all(frozenset(s) in Lset for s in combinations(c, k))]
        print("C%d after prune:" % (k + 1), sorted(tuple(sorted(c)) for c in cands))
        Lk = [c for c in cands if support(c) >= min_sup]   # COUNT step
        k += 1
    return frequent

def rules(frequent):
    print("\nAssociation rules (confidence >= %.2f):" % min_conf)
    for s, sup in frequent.items():
        if len(s) < 2: continue
        for r in range(1, len(s)):
            for X in map(frozenset, combinations(s, r)):
                conf = sup / support(X)
                if conf >= min_conf:
                    print("  %s -> %s  support=%d confidence=%.2f" % (
                        sorted(X), sorted(s - X), sup, conf))

if __name__ == "__main__":
    freq = apriori()
    print("\nTotal frequent itemsets:", len(freq))
    rules(freq)
