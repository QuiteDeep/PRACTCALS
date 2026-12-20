# FP-tree construction + FP-growth mining from scratch (no sklearn / pandas)
transactions = [
    ["ANN", "CC", "TC", "CG"], ["CC", "D", "CG"], ["ANN", "CC", "TC", "CG"],
    ["ANN", "CC", "D", "CG"], ["ANN", "CC", "D", "TC", "CG"], ["CC", "D", "TC"],
]
min_sup = 3

class Node:
    def __init__(self, item, parent):
        self.item, self.count, self.parent, self.children = item, 0, parent, {}

def build_tree(weighted):
    """weighted = list of (items, count). Returns root, header table, item order."""
    freq = {}
    for items, c in weighted:                       # scan 1: count items
        for i in items: freq[i] = freq.get(i, 0) + c
    freq = {i: c for i, c in freq.items() if c >= min_sup}
    order = sorted(freq, key=lambda i: (-freq[i], i))   # decreasing support
    rank = {i: r for r, i in enumerate(order)}
    root, header = Node(None, None), {i: [] for i in order}   # header: item -> its nodes (node-links)
    for items, c in weighted:                       # scan 2: insert each transaction
        node = root
        for i in sorted([x for x in items if x in rank], key=rank.get):
            if i not in node.children:
                node.children[i] = Node(i, node)
                header[i].append(node.children[i])
            node = node.children[i]
            node.count += c
    return root, header, order

def show(node, depth=0):
    for ch in node.children.values():
        print("  " * depth + "%s:%d" % (ch.item, ch.count))
        show(ch, depth + 1)

def mine(weighted, suffix, result):
    root, header, order = build_tree(weighted)
    for item in reversed(order):                    # least frequent item first
        sup = sum(n.count for n in header[item])
        pattern = suffix + [item]
        result[frozenset(pattern)] = sup
        base = []                                   # conditional pattern base
        for n in header[item]:
            path, p = [], n.parent
            while p.item is not None:
                path.append(p.item); p = p.parent
            if path: base.append((path[::-1], n.count))
        if len(suffix) == 0:
            print("\nItem %s: support=%d" % (item, sup))
            print("  conditional pattern base:", base)
        mine(base, pattern, result)                 # recurse on conditional FP-tree
    return result

data = [(t, 1) for t in transactions]
root, header, order = build_tree(data)
print("Item order:", order)
print("FP-tree:"); show(root)
print("Header table:", {i: [n.count for n in ns] for i, ns in header.items()})
result = mine(data, [], {})
print("\nFrequent itemsets (%d):" % len(result))
for s in sorted(result, key=lambda x: (len(x), sorted(x))):
    print("  ", sorted(s), result[s])
