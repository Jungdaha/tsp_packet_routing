# Packet Routing Planning using Traveling Salesman Problem (Topic 1c)

- **Student:** Dahye Jung
- **Selected Problem & Variant:** `1c` – Traveling Salesman Problem (TSP): Packet Routing Planning
- **Application Type:** Desktop GUI Application (`tkinter` + `matplotlib`)
- **Tech Stack:** Python 3.11+ (tested on Python 3.14), `matplotlib` (route visualization), `pytest` (automated testing), `tkinter` (standard library desktop GUI)

---

## 1. Project Structure

```text
tsp_packet_routing/
├── README.md               # Project documentation, algorithm details, benchmark results, and usage guide
├── requirements.txt        # Python dependencies (matplotlib, pytest)
├── app.py                  # Desktop GUI to select an instance file, solve, and visualize the route
├── src/
│   ├── __init__.py
│   ├── cost.py             # Round-trip cost evaluation and tour validity (feasibility) checks
│   ├── algorithms.py       # Brute-force reference solver and Nearest Neighbour + 2-opt heuristic
│   ├── plot.py             # Directed packet route visualization using Matplotlib
│   └── generator.py        # Deterministic (fixed seed=42) small & medium dataset generator
├── data/                   # 3 small and 3 medium JSON instances (including a known-optimum case)
└── tests/
    └── test_tsp.py         # Automated tests: known answers, edge cases, and 100-instance benchmark
```

---

## 2. Algorithm Description

### Main Heuristic: Nearest Neighbour + 2-opt Local Search
1. **Idea:** Construct a fast initial round-trip route starting from Node `0` (central monitoring server or gateway) by greedily visiting the closest unvisited node, then iteratively improve the route using 2-opt segment reversals until a local optimum is reached.
2. **Steps:**
   - **Step 1 (Nearest Neighbour Initialization):** Start at Node `0` and mark it as visited. Repeatedly move to the unvisited node `v` with the minimum outgoing cost `cost_matrix[current][v]` until all nodes are visited, then return to Node `0`.
   - **Step 2 (2-opt Local Improvement):** Keep Node `0` fixed as the origin. For every pair of indices `i < j`, reverse the sub-segment `tour[i+1 .. j]` and evaluate the full round-trip cost using `tour_cost()`. If the new tour has a strictly lower cost, accept it and restart the search. Repeat until no segment reversal reduces the total cost.
3. **Input & Output:**
   - **Input:** An $N \times N$ routing cost matrix (`cost_matrix`) representing composite network costs (latency + hop count, or transmission time + battery energy), along with 2D node layout coordinates (`points`) for visualization.
   - **Output:** A valid permutation `tour` starting at `0` that visits every node once and returns to `0`, paired with its verified total cost.
4. **Strengths & Weaknesses:**
   - **Strengths:** Runs in fast polynomial time ($O(N^2)$ per 2-opt improvement pass), easily scales to medium-sized networks (22–30+ nodes) where brute force is intractable, and handles asymmetric graphs accurately by recomputing full tour costs via the single cost function.
   - **Weaknesses:** Can converge to a local optimum rather than the global optimum, especially on heavily asymmetric instances, and requires full-tour re-evaluation during 2-opt moves when edge weights are asymmetric.
5. **Why It Fits My Scenarios:**
   - **Scenario 1 (25 Campus Wi-Fi Routers – Symmetric):** Evaluating all $24!$ permutations is impossible before morning classes. Nearest Neighbour + 2-opt finds a near-optimal diagnostic loop across symmetric latency and hop-count costs in milliseconds.
   - **Scenario 2 (22 Wireless Parking Sensors – Asymmetric):** Physical obstacles (parked cars) and wireless interference create directional asymmetry ($A \to B \neq B \to A$). By evaluating complete reversed segments against the asymmetric cost matrix, the algorithm minimizes battery depletion and transmission time effectively.

---

## 3. Small-Instance Benchmark Results (vs. Brute Force)

The main heuristic (`two_opt_tsp`) was evaluated against the exact `brute_force_tsp` reference solver across **100 randomly generated small instances** ($N \in [4, 8]$, 50 symmetric and 50 asymmetric, seed `123`):
- **Optimum Found Rate:** `68/100 (68%)`
- **Average Optimality Gap:** `2.17%`

*(Note: `data/small_1_known_square.json` is a hand-calculated 4-node symmetric instance whose known optimal tour `[0, 1, 2, 3]` has a total cost of `40.0`.)*

---

## 4. How to Install, Run, Test, and Visualize

Open a terminal inside the root `tsp_packet_routing/` folder (works identically after unpacking the ZIP in a new directory):

### 1) Install Dependencies
```bash
python -m pip install -r requirements.txt
```

### 2) Generate Datasets (Optional — 3 small & 3 medium files are already in `data/`)
```bash
python -m src.generator
```

### 3) Run Automated Tests (`pytest`)
Runs known-answer checks, edge-case tests (`n=1`, `n=2`, zero-cost nodes), and the 100-instance brute-force comparison:
```bash
python -m pytest -s
```

### 4) Run the Desktop GUI & Visualization
```bash
python app.py
```
1. Click **1. Choose Instance File (.json)** and select any file from `data/` (e.g., `small_1_known_square.json`, `medium_1_campus_25.json`, or `medium_2_parking_22.json`).
2. Click **2. Solve** to compute the route and display the plotted network graph together with the total cost and validity status (`VALID`).