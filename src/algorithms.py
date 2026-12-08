from itertools import permutations
from src.cost import tour_cost, is_valid_tour


def brute_force_tsp(cost_matrix: list[list[float]]) -> tuple[list[int], float]:
    """Exact reference solver for small instances."""
    n = len(cost_matrix)
    if n == 0:
        return [], 0.0
    if n == 1:
        return [0], 0.0

    best_tour = None
    best_cost = float("inf")

    for rest in permutations(range(1, n)):
        tour = [0, *rest]
        c = tour_cost(cost_matrix, tour)
        if c < best_cost:
            best_cost = c
            best_tour = tour

    assert best_tour is not None and is_valid_tour(n, best_tour)
    return best_tour, best_cost


def nearest_neighbour_tsp(cost_matrix: list[list[float]]) -> list[int]:
    """Constructs an initial tour greedily starting from node 0."""
    n = len(cost_matrix)
    if n == 0:
        return []
    if n == 1:
        return [0]

    visited = [False] * n
    tour = [0]
    visited[0] = True
    curr = 0

    for _ in range(n - 1):
        next_node = -1
        min_edge = float("inf")
        for candidate in range(n):
            if not visited[candidate] and cost_matrix[curr][candidate] < min_edge:
                min_edge = cost_matrix[curr][candidate]
                next_node = candidate
        visited[next_node] = True
        tour.append(next_node)
        curr = next_node

    return tour


def two_opt_tsp(cost_matrix: list[list[float]]) -> tuple[list[int], float]:
    """Main heuristic algorithm: Nearest Neighbour + 2-opt local search."""
    n = len(cost_matrix)
    if n == 0:
        return [], 0.0
    if n <= 2:
        tour = list(range(n))
        return tour, tour_cost(cost_matrix, tour)

    tour = nearest_neighbour_tsp(cost_matrix)
    best_cost = tour_cost(cost_matrix, tour)

    improved = True
    while improved:
        improved = False
        # Fix index 0 as the start node; test reversing segments tour[i+1 : j+1]
        for i in range(0, n - 2):
            for j in range(i + 2, n):
                new_tour = tour[: i + 1] + list(reversed(tour[i + 1 : j + 1])) + tour[j + 1 :]
                new_cost = tour_cost(cost_matrix, new_tour)
                if new_cost < best_cost - 1e-9:
                    tour = new_tour
                    best_cost = new_cost
                    improved = True
                    break
            if improved:
                break

    final_cost = tour_cost(cost_matrix, tour)
    assert is_valid_tour(n, tour)
    return tour, final_cost