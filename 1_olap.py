# OLAP operations - menu driven (no pandas / no sklearn)
from itertools import combinations

dims = ["year", "quarter", "region", "product"]
# each row: (year, quarter, region, product, sales)
data = [
    (2023, "Q1", "East", "Pen",   100), (2023, "Q1", "West", "Pen",   150),
    (2023, "Q2", "East", "Book",  200), (2023, "Q2", "West", "Book",  120),
    (2024, "Q1", "East", "Pen",   130), (2024, "Q1", "West", "Book",  170),
    (2024, "Q2", "East", "Book",  210), (2024, "Q2", "West", "Pen",    90),
]
# levels of the cube: top = most summarised, bottom = most detailed
levels = [[], ["year"], ["year", "quarter"], ["year", "quarter", "region"], dims]
level = 2                                  # start at year + quarter

def group_by(rows, dim_names):             # SUM of sales over the chosen dimensions
    idx = [dims.index(d) for d in dim_names]
    out = {}
    for r in rows:
        key = tuple(r[i] for i in idx)
        out[key] = out.get(key, 0) + r[-1]
    return out

def show(title, rows, dim_names):
    res = group_by(rows, dim_names)
    print("\n" + title)
    print("  " + " | ".join(dim_names + ["sales"]))
    for k in sorted(res):
        print("  " + " | ".join(map(str, k + (res[k],))))

def values_of(dim):                        # distinct values of one dimension
    i = dims.index(dim)
    return sorted({r[i] for r in data}, key=str)

def pick_one(title, options):              # numbered menu, returns the chosen option
    print("\n" + title)
    for n, o in enumerate(options, 1):
        print("  %d. %s" % (n, o))
    while True:
        s = input("Enter choice: ").strip()
        if s.isdigit() and 1 <= int(s) <= len(options):
            return options[int(s) - 1]
        print("Invalid choice, try again.")

def pick_many(title, options):             # e.g. 1,3
    print("\n" + title)
    for n, o in enumerate(options, 1):
        print("  %d. %s" % (n, o))
    while True:
        s = input("Enter numbers separated by comma: ").replace(" ", "")
        try:
            nums = sorted({int(x) for x in s.split(",")})
            if nums and all(1 <= x <= len(options) for x in nums):
                return [options[x - 1] for x in nums]
        except ValueError:
            pass
        print("Invalid input, try again.")

def name(lv):
    return " + ".join(levels[lv]) if levels[lv] else "ALL (grand total)"

def roll_up():
    global level
    if level == 0:
        print("\nAlready at the top level (ALL)."); return
    level -= 1
    show("ROLL-UP -> now at level: " + name(level), data, levels[level])

def drill_down():
    global level
    if level == len(levels) - 1:
        print("\nAlready at the lowest level."); return
    level += 1
    show("DRILL-DOWN -> now at level: " + name(level), data, levels[level])

def slice_op():
    dim = pick_one("SLICE: select the dimension to fix", dims)
    val = pick_one("Select value of %s" % dim, values_of(dim))
    i = dims.index(dim)
    rows = [r for r in data if r[i] == val]
    rest = [d for d in dims if d != dim]
    show("SLICE: %s = %s" % (dim, val), rows, rest)

def dice_op():
    cond = {}
    while True:
        left = [d for d in dims if d not in cond]
        if not left:
            break
        opts = left + ["DONE - run the dice"]
        dim = pick_one("DICE: add a condition on which dimension?", opts)
        if dim.startswith("DONE"):
            break
        cond[dim] = pick_many("Select values of %s" % dim, values_of(dim))
        print("Conditions so far:", cond)
    if not cond:
        print("No condition given."); return
    rows = [r for r in data if all(r[dims.index(d)] in v for d, v in cond.items())]
    show("DICE: %s" % cond, rows, dims)

def pivot_op():
    r = pick_one("PIVOT: choose the ROW dimension", dims)
    c = pick_one("Choose the COLUMN dimension", [d for d in dims if d != r])
    cells = group_by(data, [r, c])
    rv = sorted({k[0] for k in cells}, key=str); cv = sorted({k[1] for k in cells}, key=str)
    print("\nPIVOT: %s (rows) x %s (columns)" % (r, c))
    print("  %-8s" % "" + "".join("%-8s" % x for x in cv))
    for a in rv:
        print("  %-8s" % a + "".join("%-8s" % cells.get((a, b), 0) for b in cv))

def full_cube():
    for n in range(len(dims) + 1):
        for combo in combinations(dims, n):
            show("Cuboid: " + (" + ".join(combo) if combo else "ALL"), data, list(combo))

menu = [("Show base data", lambda: show("BASE DATA", data, dims)),
        ("Roll-up (go one level up)", roll_up),
        ("Drill-down (go one level down)", drill_down),
        ("Slice", slice_op),
        ("Dice", dice_op),
        ("Pivot", pivot_op),
        ("Show full data cube (all cuboids)", full_cube)]

while True:
    print("\n========== OLAP MENU ==========")
    print("Current level:", name(level))
    for n, (label, _) in enumerate(menu, 1):
        print("  %d. %s" % (n, label))
    print("  0. Exit")
    ch = input("Enter your choice: ").strip()
    if ch == "0":
        print("Bye!"); break
    if ch.isdigit() and 1 <= int(ch) <= len(menu):
        menu[int(ch) - 1][1]()
    else:
        print("Invalid choice, try again.")