# PAM (k-medoids) from scratch (no sklearn / pandas)
points = {1: (2, 6), 2: (3, 4), 3: (3, 8), 4: (4, 7),
          5: (6, 2), 6: (6, 4), 7: (7, 3), 8: (7, 4)}
k = 2
medoids = [1, 3]                       # initial medoids (arbitrary)

def d(a, b):                           # Manhattan distance
    return abs(points[a][0] - points[b][0]) + abs(points[a][1] - points[b][1])

def total_cost(meds):                  # sum of distance to nearest medoid
    return sum(min(d(o, m) for m in meds) for o in points if o not in meds)

def clusters(meds):
    out = {m: [m] for m in meds}
    for o in points:
        if o not in meds:
            out[min(meds, key=lambda m: d(o, m))].append(o)
    return out

it = 0
while True:
    it += 1
    base = total_cost(medoids)
    print("Iteration %d  medoids=%s  cost=%d" % (it, medoids, base))
    best = None                        # (swap cost C, old medoid, new object)
    for i in medoids:
        for h in points:
            if h in medoids:
                continue
            new = [h if m == i else m for m in medoids]
            c = total_cost(new) - base           # C = new cost - old cost
            print("   swap O%d -> O%d : C = %d" % (i, h, c))
            if best is None or c < best[0]:
                best = (c, i, h)
    if best[0] < 0:                              # negative = improvement
        print("  best swap O%d -> O%d (C=%d)" % (best[1], best[2], best[0]))
        medoids = [best[2] if m == best[1] else m for m in medoids]
    else:
        print("  no negative C -> stop")
        break

print("\nFinal medoids:", medoids, " cost =", total_cost(medoids))
for m, objs in clusters(medoids).items():
    print("  cluster of O%d:" % m, objs)
