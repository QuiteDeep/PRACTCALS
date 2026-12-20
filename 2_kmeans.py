# K-Means from scratch (no sklearn / pandas)
import math

points = [(2, 10), (2, 5), (8, 4), (5, 8), (7, 5), (6, 4), (1, 2), (4, 9)]
k = 3
init_idx = [0, 3, 6]          # indexes of the points taken as first centroids

def dist(a, b):                # Euclidean distance
    return math.sqrt(sum((x - y) ** 2 for x, y in zip(a, b)))

def mean(cluster):
    n = len(cluster)
    return tuple(sum(p[i] for p in cluster) / n for i in range(len(cluster[0])))

centroids = [points[i] for i in init_idx]
it = 0
while True:
    it += 1
    clusters = [[] for _ in range(k)]
    for p in points:                                   # assignment step
        j = min(range(k), key=lambda c: dist(p, centroids[c]))
        clusters[j].append(p)
    new = [mean(c) if c else centroids[j] for j, c in enumerate(clusters)]  # update step
    print("Iteration", it)
    for j in range(k):
        print("  C%d centroid=%s points=%s" % (j + 1, tuple(round(x, 2) for x in new[j]), clusters[j]))
    if new == centroids:                               # no change -> stop
        break
    centroids = new

sse = sum(dist(p, centroids[j]) ** 2 for j in range(k) for p in clusters[j])
print("Converged. SSE =", round(sse, 3))
