def is_valid_tour(n: int, tour: list[int]) -> bool:
    """Checks if the tour starts at 0 and visits every node 0..n-1 exactly once."""
    if n == 0:
        return tour == []
    if len(tour) != n:
        return False
    if tour[0] != 0:
        return False
    return set(tour) == set(range(n))


def tour_cost(cost_matrix: list[list[float]], tour: list[int]) -> float:
    """Single source of truth for calculating the total round-trip routing cost."""
    n = len(cost_matrix)
    if n <= 1:
        return 0.0
    if not is_valid_tour(n, tour):
        raise ValueError(f"Invalid tour: {tour}")

    total = 0.0
    for i in range(n - 1):
        total += cost_matrix[tour[i]][tour[i + 1]]
    # Return to the starting node (central server / gateway)
    total += cost_matrix[tour[-1]][tour[0]]
    return round(total, 4)