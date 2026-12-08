import json
import os
import random
from src.cost import tour_cost, is_valid_tour
from src.algorithms import brute_force_tsp, two_opt_tsp
from src.generator import generate_instance


def test_known_hand_calculated_answer():
    with open(os.path.join("data", "small_1_known_square.json"), "r", encoding="utf-8") as f:
        inst = json.load(f)
    matrix = inst["cost_matrix"]
    expected_opt = inst["known_optimal_cost"]

    # Check cost function directly against hand calculation
    assert tour_cost(matrix, [0, 1, 2, 3]) == expected_opt

    bf_tour, bf_cost = brute_force_tsp(matrix)
    heur_tour, heur_cost = two_opt_tsp(matrix)

    assert bf_cost == expected_opt
    assert heur_cost == expected_opt
    assert is_valid_tour(len(matrix), heur_tour)


def test_edge_cases():
    # 1 node
    t1, c1 = two_opt_tsp([[0.0]])
    assert t1 == [0] and c1 == 0.0 and is_valid_tour(1, t1)

    # 2 nodes (asymmetric)
    m2 = [[0.0, 5.0], [12.0, 0.0]]
    t2, c2 = two_opt_tsp(m2)
    assert t2 == [0, 1] and c2 == 17.0 and is_valid_tour(2, t2)

    # Co-located / zero-cost nodes
    m3 = [[0.0, 0.0, 0.0], [0.0, 0.0, 0.0], [0.0, 0.0, 0.0]]
    t3, c3 = two_opt_tsp(m3)
    assert c3 == 0.0 and is_valid_tour(3, t3)


def test_heuristic_vs_brute_force_100_random_instances():
    rng = random.Random(123)
    exact_matches = 0
    total_gap_pct = 0.0
    num_trials = 100

    for idx in range(num_trials):
        n = rng.randint(4, 8)
        asymmetric = (idx % 2 == 1)  # 50 symmetric + 50 asymmetric instances
        inst = generate_instance(rng, n, f"rand_{idx}", asymmetric, "random test")
        matrix = inst["cost_matrix"]

        bf_tour, bf_cost = brute_force_tsp(matrix)
        heur_tour, heur_cost = two_opt_tsp(matrix)

        assert is_valid_tour(n, heur_tour)
        # Heuristic must never beat brute force (if it does, there is a bug)
        assert heur_cost >= bf_cost - 1e-9

        if abs(heur_cost - bf_cost) < 1e-6:
            exact_matches += 1
        if bf_cost > 0:
            total_gap_pct += ((heur_cost - bf_cost) / bf_cost) * 100.0

    avg_gap = total_gap_pct / num_trials
    print(f"\n[Benchmark 100 Small Instances] Exact Optimum Found: {exact_matches}/{num_trials} ({exact_matches}%), Avg Gap: {avg_gap:.2f}%")