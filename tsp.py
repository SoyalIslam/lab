def tsp_bruteforce(dist):
    from itertools import permutations

    n = len(dist)
    best_cost = float('inf')
    best_path = None

    for perm in permutations(range(1, n)):  # start fixed at 0
        path = (0,) + perm + (0,)
        cost = sum(dist[path[i]][path[i+1]] for i in range(n))
        if cost < best_cost:
            best_cost = cost
            best_path = path

    return best_cost, best_path
dist = [
    [0, 10, 15, 20],
    [10, 0, 35, 25],
    [15, 35, 0, 30],
    [20, 25, 30, 0]
]

print(tsp_bruteforce(dist))