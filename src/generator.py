import json
import math
import os
import random


def generate_instance(
    rng: random.Random,
    n: int,
    name: str,
    asymmetric: bool,
    description: str,
) -> dict:
    # Generate 2D layout coordinates for visualization
    points = []
    for i in range(n):
        angle = 2 * math.pi * i / n
        radius = rng.uniform(35.0, 95.0) if i > 0 else 0.0
        x = round(50.0 + radius * math.cos(angle), 2)
        y = round(50.0 + radius * math.sin(angle), 2)
        points.append({"id": i, "x": x, "y": y})

    cost_matrix = [[0.0] * n for _ in range(n)]
    for i in range(n):
        for j in range(n):
            if i == j:
                continue
            dist = math.hypot(points[i]["x"] - points[j]["x"], points[i]["y"] - points[j]["y"])
            if not asymmetric:
                if i < j:
                    # Scenario 1: Symmetric composite cost (latency + hop count)
                    hops = rng.randint(1, 5)
                    cost = round(dist * 0.4 + hops * 3.5, 2)
                    cost_matrix[i][j] = cost
                    cost_matrix[j][i] = cost
            else:
                # Scenario 2: Asymmetric composite cost (transmission time + battery energy)
                interference = rng.uniform(0.7, 1.8)
                cost_matrix[i][j] = round(dist * 0.35 * interference + rng.uniform(2.0, 10.0), 2)

    return {
        "name": name,
        "description": description,
        "asymmetric": asymmetric,
        "points": points,
        "cost_matrix": cost_matrix,
    }


def create_all_datasets(output_dir: str = "data") -> None:
    os.makedirs(output_dir, exist_ok=True)
    rng = random.Random(42)  # Fixed seed for reproducibility

    # 1. Small #1: Hand-verified known optimal answer (4 nodes on a square, optimal perimeter = 40.0)
    small_known = {
        "name": "small_1_known_square (n=4)",
        "description": "Hand-calculated symmetric 4-node network. Optimal tour [0, 1, 2, 3] has cost 40.0.",
        "asymmetric": False,
        "known_optimal_cost": 40.0,
        "points": [
            {"id": 0, "x": 0.0, "y": 0.0},
            {"id": 1, "x": 10.0, "y": 0.0},
            {"id": 2, "x": 10.0, "y": 10.0},
            {"id": 3, "x": 0.0, "y": 10.0},
        ],
        "cost_matrix": [
            [0.0, 10.0, 25.0, 10.0],
            [10.0, 0.0, 10.0, 25.0],
            [25.0, 10.0, 0.0, 10.0],
            [10.0, 25.0, 10.0, 0.0],
        ],
    }

    # 2. Small #2 & #3
    small_sym = generate_instance(rng, 7, "small_2_campus_routers (n=7)", False, "Small symmetric campus Wi-Fi routers")
    small_asym = generate_instance(rng, 8, "small_3_parking_sensors (n=8)", True, "Small asymmetric wireless parking sensors")

    # 3. Medium #1, #2, #3 (Matching the exact report scenarios: 25 routers & 22 sensors + 30 mixed)
    med_sc1 = generate_instance(
        rng, 25, "medium_1_scenario1_campus_25_routers", False,
        "Scenario 1: 25 university campus Wi-Fi routers (symmetric latency + hop count)"
    )
    med_sc2 = generate_instance(
        rng, 22, "medium_2_scenario2_parking_22_sensors", True,
        "Scenario 2: 22 smart parking lot wireless sensors (asymmetric time + battery energy)"
    )
    med_sc3 = generate_instance(
        rng, 30, "medium_3_large_asymmetric_30_nodes", True,
        "Extended asymmetric sensor network with 30 nodes"
    )

    files = {
        "small_1_known_square.json": small_known,
        "small_2_campus_7.json": small_sym,
        "small_3_parking_8.json": small_asym,
        "medium_1_campus_25.json": med_sc1,
        "medium_2_parking_22.json": med_sc2,
        "medium_3_network_30.json": med_sc3,
    }

    for filename, content in files.items():
        with open(os.path.join(output_dir, filename), "w", encoding="utf-8") as f:
            json.dump(content, f, indent=2)
    print(f"Generated {len(files)} dataset files in '{output_dir}/'.")


if __name__ == "__main__":
    create_all_datasets()