import heapq
from itertools import permutations
from math import inf
import time


INF = inf


def reduce_matrix(matrix):
    """Return a reduced copy of the matrix and the reduction cost."""
    m = [row[:] for row in matrix]
    n = len(m)
    reduction_cost = 0

    # Row reduction
    for i in range(n):
        finite_values = [x for x in m[i] if x != INF]
        if finite_values:
            row_min = min(finite_values)
            if row_min > 0:
                reduction_cost += row_min
                for j in range(n):
                    if m[i][j] != INF:
                        m[i][j] -= row_min

    # Column reduction
    for j in range(n):
        finite_values = [m[i][j] for i in range(n) if m[i][j] != INF]
        if finite_values:
            col_min = min(finite_values)
            if col_min > 0:
                reduction_cost += col_min
                for i in range(n):
                    if m[i][j] != INF:
                        m[i][j] -= col_min

    return m, reduction_cost


def branch_and_bound(cost):
    """
    Travelling Salesman Problem using Matrix Reduction
    + Branch and Bound.
    Returns the optimal Hamiltonian cycle starting and ending at city 0.
    """
    n = len(cost)

    if n == 1:
        return [0, 0], 0

    root_matrix = [row[:] for row in cost]
    for i in range(n):
        root_matrix[i][i] = INF

    reduced_root, root_bound = reduce_matrix(root_matrix)

    # (bound, unique_id, path, matrix, level, current_cost)
    heap = []
    counter = 0
    heapq.heappush(
        heap,
        (root_bound, counter, [0], reduced_root, 0, 0)
    )

    best_cost = INF
    best_path = None

    while heap:
        bound, _, path, matrix, level, current_cost = heapq.heappop(heap)

        if bound >= best_cost:
            continue

        current = path[-1]

        # Complete tour
        if level == n - 1:
            return_cost = cost[current][0]
            if return_cost != INF:
                total_cost = current_cost + return_cost
                if total_cost < best_cost:
                    best_cost = total_cost
                    best_path = path + [0]
            continue

        # Try every unvisited city
        for next_city in range(1, n):
            if next_city in path:
                continue

            edge_cost = cost[current][next_city]
            if edge_cost == INF:
                continue

            new_current_cost = current_cost + edge_cost

            if new_current_cost >= best_cost:
                continue

            child_matrix = [row[:] for row in matrix]

            # Prevent returning to the start too early
            for j in range(n):
                child_matrix[current][j] = INF

            # Prevent revisiting the selected city
            for i in range(n):
                child_matrix[i][next_city] = INF

            # Prevent subtours
            child_matrix[next_city][0] = INF

            reduced_child, extra_bound = reduce_matrix(child_matrix)
            child_bound = new_current_cost + extra_bound

            if child_bound < best_cost:
                counter += 1
                heapq.heappush(
                    heap,
                    (
                        child_bound,
                        counter,
                        path + [next_city],
                        reduced_child,
                        level + 1,
                        new_current_cost
                    )
                )

    return best_path, best_cost


def brute_force(cost):
    """Brute-force TSP used for verification on small inputs."""
    n = len(cost)
    if n == 1:
        return [0, 0], 0

    best_cost = INF
    best_path = None

    for perm in permutations(range(1, n)):
        path = [0] + list(perm) + [0]

        total = 0
        valid = True

        for i in range(n):
            edge = cost[path[i]][path[i + 1]]
            if edge == INF:
                valid = False
                break
            total += edge

        if valid and total < best_cost:
            best_cost = total
            best_path = path

    return best_path, best_cost


def solve_tsp(cost, verify=True):
    start = time.perf_counter()
    path, total_cost = branch_and_bound(cost)
    elapsed_ms = (time.perf_counter() - start) * 1000

    verification = None

    if verify and len(cost) <= 9:
        v_start = time.perf_counter()
        brute_path, brute_cost = brute_force(cost)
        verification_ms = (time.perf_counter() - v_start) * 1000

        verification = {
            "path": brute_path,
            "cost": None if brute_cost == INF else brute_cost,
            "matches": (
                path is not None
                and brute_path is not None
                and total_cost == brute_cost
            ),
            "execution_ms": round(verification_ms, 4)
        }

    return {
        "path": path,
        "cost": None if total_cost == INF else total_cost,
        "execution_ms": round(elapsed_ms, 4),
        "verification": verification
    }
