# BIRCH: CF-tree construction from scratch (no sklearn / pandas)
import math

B = 2          # branching factor: max entries in a node
T = 1.5        # threshold: max radius of a leaf sub-cluster

class CF:                                   # Clustering Feature = (N, LS, SS)
    def __init__(self, p=None, dim=2):
        self.n = 0; self.ls = [0.0] * dim; self.ss = 0.0
        if p is not None: self.add(p)
    def add(self, p):
        self.n += 1
        for i, x in enumerate(p): self.ls[i] += x
        self.ss += sum(x * x for x in p)
    def merge(self, o):                     # additive property
        self.n += o.n; self.ss += o.ss
        for i in range(len(self.ls)): self.ls[i] += o.ls[i]
    def centroid(self): return [x / self.n for x in self.ls]
    def radius(self):
        c = self.centroid()
        return math.sqrt(max(self.ss / self.n - sum(x * x for x in c), 0))
    def copy(self):
        c = CF(dim=len(self.ls)); c.n = self.n; c.ls = self.ls[:]; c.ss = self.ss; return c

def dist(a, b): return math.sqrt(sum((x - y) ** 2 for x, y in zip(a, b)))

class Node:
    def __init__(self, leaf): self.leaf = leaf; self.entries = []; self.children = []

def node_cf(node):                          # CF of a whole node = sum of its entries
    cf = CF(dim=len(node.entries[0].ls))
    for e in node.entries: cf.merge(e)
    return cf

def split(node):                            # farthest pair = seeds, others go to nearer seed
    es = node.entries
    a, b = max(((i, j) for i in range(len(es)) for j in range(i + 1, len(es))),
               key=lambda ij: dist(es[ij[0]].centroid(), es[ij[1]].centroid()))
    n1, n2 = Node(node.leaf), Node(node.leaf)
    for i, e in enumerate(es):
        near1 = dist(e.centroid(), es[a].centroid()) <= dist(e.centroid(), es[b].centroid())
        tgt = n1 if near1 else n2
        tgt.entries.append(e)
        if not node.leaf: tgt.children.append(node.children[i])
    return n1, n2

def insert(node, p):
    """returns None, or (n1, n2) if this node was split"""
    if node.leaf:
        if node.entries:
            i = min(range(len(node.entries)), key=lambda i: dist(node.entries[i].centroid(), p))
            trial = node.entries[i].copy(); trial.add(p)
            if trial.radius() <= T:         # absorb if radius stays <= T
                node.entries[i] = trial; return None
        node.entries.append(CF(p, len(p)))  # else new sub-cluster
    else:
        i = min(range(len(node.entries)), key=lambda i: dist(node.entries[i].centroid(), p))
        res = insert(node.children[i], p)
        if res is None:
            node.entries[i].add(p)
        else:                               # child split -> replace by two
            node.children[i:i + 1] = list(res)
            node.entries[i:i + 1] = [node_cf(res[0]), node_cf(res[1])]
    return split(node) if len(node.entries) > B else None

def build(points):
    root = Node(True)
    for p in points:
        res = insert(root, p)
        if res:                             # root split -> tree grows taller
            new = Node(False); new.children = list(res)
            new.entries = [node_cf(res[0]), node_cf(res[1])]; root = new
    return root

def show(node, depth=0):
    for i, e in enumerate(node.entries):
        c = [round(x, 2) for x in e.centroid()]
        print("  " * depth + "CF(N=%d, LS=%s, SS=%s) centroid=%s%s" % (
            e.n, [round(x, 2) for x in e.ls], round(e.ss, 2), c, "" if node.leaf else "  ->"))
        if not node.leaf: show(node.children[i], depth + 1)

def leaves(node):
    if node.leaf: return node.entries
    return [e for ch in node.children for e in leaves(ch)]

points = [(1, 1), (1.5, 2), (2, 1), (8, 8), (8.5, 9), (9, 8), (1, 2), (9, 9), (4, 5), (4.5, 5.5)]
root = build(points)
print("B =", B, " T =", T, "\nCF tree:")
show(root)
print("\nLeaf sub-clusters (final clusters):")
for i, e in enumerate(leaves(root), 1):
    print("  %d: N=%d centroid=%s radius=%.2f" % (i, e.n, [round(x, 2) for x in e.centroid()], e.radius()))
