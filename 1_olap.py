# OLAP operations on a small sales cube (no pandas)
from itertools import combinations

dims = ["year", "quarter", "region", "product"]
# each row: (year, quarter, region, product, sales)
data = [
    (2023, "Q1", "East", "Pen",   100), (2023, "Q1", "West", "Pen",   150),
    (2023, "Q2", "East", "Book",  200), (2023, "Q2", "West", "Book",  120),
    (2024, "Q1", "East", "Pen",   130), (2024, "Q1", "West", "Book",  170),
    (2024, "Q2", "East", "Book",  210), (2024, "Q2", "West", "Pen",    90),
]

def group_by(rows, dim_names):
    """Aggregate (SUM of sales) over the chosen dimensions."""
    idx = [dims.index(d) for d in dim_names]
    out = {}
    for r in rows:
        key = tuple(r[i] for i in idx)
        out[key] = out.get(key, 0) + r[-1]
    return out

def show(title, result, names):
    print("\n" + title)
    print("  " + " | ".join(names) + " | sales")
    for k in sorted(result):
        print("  " + " | ".join(map(str, k)) + " | " + str(result[k]))

def roll_up(rows, dim_names):          # fewer dimensions = higher level
    return group_by(rows, dim_names)

def drill_down(rows, dim_names):       # more dimensions = lower level
    return group_by(rows, dim_names)

def slice_(rows, dim, value):          # fix ONE dimension
    i = dims.index(dim)
    return [r for r in rows if r[i] == value]

def dice(rows, conditions):            # fix SEVERAL dimensions (value lists)
    return [r for r in rows
            if all(r[dims.index(d)] in vals for d, vals in conditions.items())]

def pivot(rows, row_dim, col_dim):     # rotate the view
    cells = group_by(rows, [row_dim, col_dim])
    rvals = sorted({k[0] for k in cells}); cvals = sorted({k[1] for k in cells})
    print("\nPivot: %s (rows) x %s (columns)" % (row_dim, col_dim))
    print("  %-8s" % "" + "".join("%-8s" % c for c in cvals))
    for r in rvals:
        print("  %-8s" % r + "".join("%-8s" % cells.get((r, c), 0) for c in cvals))

def full_cube(rows):                   # every group-by (2^n cuboids)
    for n in range(len(dims) + 1):
        for combo in combinations(dims, n):
            res = group_by(rows, list(combo))
            print("\nCuboid", combo if combo else "(ALL)")
            for k in sorted(res):
                print("  ", k, "->", res[k])

show("Base: year, quarter, region", group_by(data, ["year", "quarter", "region"]),
     ["year", "quarter", "region"])
show("ROLL-UP quarter -> year", roll_up(data, ["year", "region"]), ["year", "region"])
show("DRILL-DOWN year -> year+quarter", drill_down(data, ["year", "quarter"]),
     ["year", "quarter"])
show("SLICE year = 2024", group_by(slice_(data, "year", 2024), ["quarter", "region"]),
     ["quarter", "region"])
show("DICE region in {East}, product in {Pen, Book}, year in {2023}",
     group_by(dice(data, {"region": ["East"], "product": ["Pen", "Book"], "year": [2023]}),
              ["quarter", "product"]), ["quarter", "product"])
pivot(data, "region", "product")
full_cube(data)
