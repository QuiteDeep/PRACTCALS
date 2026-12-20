# Pincer-Search (bi-directional search for the Maximal Frequent Set) - no libraries
from itertools import combinations

transactions = [
    {"ANN", "CC", "TC", "CG"}, {"CC", "D", "CG"}, {"ANN", "CC", "TC", "CG"},
    {"ANN", "CC", "D", "CG"}, {"ANN", "CC", "D", "TC", "CG"}, {"CC", "D", "TC"},
]
min_sup = 3

def support(s):
    return sum(1 for t in transactions if s <= t)

def mfcs_gen(mfcs, infrequent):
    """Top-down step: split every MFCS element that contains an infrequent itemset."""
    for s in infrequent:
        for m in [m for m in mfcs if s <= m]:
            mfcs.remove(m)
            for e in s:
                new = m - {e}
                if new and not any(new <= other for other in mfcs):   # keep only maximal sets
                    mfcs.append(new)
    return mfcs

def pincer():
    items = sorted({i for t in transactions for i in t})
    mfcs = [frozenset(items)]          # top-down: starts with ALL items
    mfs = []                           # maximal frequent set found so far
    Ck = [frozenset([i]) for i in items]
    k = 1
    while Ck or mfcs:                  # stop when nothing is left in either direction
        # MFS-prune: a candidate inside an MFS element is already known to be frequent,
        # so it is NOT counted again.
        sup = {c: (min_sup if any(c <= m for m in mfs) else support(c)) for c in Ck}
        top = {m: support(m) for m in mfcs}                     # same pass counts MFCS elements
        print("\nPass %d  Ck=%s" % (k, sorted(tuple(sorted(c)) for c in Ck)))
        print("   MFCS =", sorted(tuple(sorted(m)) for m in mfcs))
        for m in mfcs:                                          # frequent MFCS element -> MFS
            if top[m] >= min_sup and not any(m <= x for x in mfs): mfs.append(m)
        print("   MFS  =", sorted(tuple(sorted(m)) for m in mfs))
        Sk = [c for c in Ck if sup[c] < min_sup]                # infrequent candidates
        Sk += [m for m in mfcs if top[m] < min_sup]             # infrequent MFCS elements too
        Lk = [c for c in Ck if sup[c] >= min_sup]               # frequent k-itemsets
        mfcs = [m for m in mfcs if top[m] < min_sup]            # frequent ones moved to MFS
        mfcs = mfcs_gen(mfcs, Sk)                               # top-down: split using Sk
        # bottom-up: join + Apriori prune
        Lset = set(Lk)
        cands = {a | b for a in Lk for b in Lk if len(a | b) == k + 1}
        cands = {c for c in cands if all(frozenset(s) in Lset for s in combinations(c, k))}
        # MFCS prune: a candidate must lie inside some MFCS element or MFS element
        cands = {c for c in cands if any(c <= m for m in mfcs) or any(c <= m for m in mfs)}
        Ck = sorted(cands, key=lambda s: sorted(s)); k += 1
    return mfs

if __name__ == "__main__":
    mfs = pincer()
    print("\nMaximal Frequent Set (MFS):")
    for m in sorted(mfs, key=lambda s: sorted(s)):
        print("  ", sorted(m), "support =", support(m))
