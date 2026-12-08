import json
import os
import tkinter as tk
from tkinter import filedialog, messagebox
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

from src.algorithms import two_opt_tsp, brute_force_tsp
from src.cost import is_valid_tour, tour_cost
from src.plot import build_tour_figure


class TSPApp:
    def __init__(self, root: tk.Tk):
        self.root = root
        self.root.title("TSP Packet Routing Planner (Topic 1c)")
        self.root.geometry("820x700")

        self.instance_data = None
        self.canvas = None

        top_frame = tk.Frame(root, pady=10, padx=10)
        top_frame.pack(fill=tk.X)

        self.btn_load = tk.Button(top_frame, text="1. Choose Instance File (.json)", command=self.load_file, width=26)
        self.btn_load.pack(side=tk.LEFT, padx=5)

        self.btn_solve = tk.Button(top_frame, text="2. Solve", command=self.solve, width=15, state=tk.DISABLED, bg="#2563eb", fg="white")
        self.btn_solve.pack(side=tk.LEFT, padx=5)

        self.lbl_file = tk.Label(top_frame, text="No file selected", fg="gray")
        self.lbl_file.pack(side=tk.LEFT, padx=10)

        self.lbl_result = tk.Label(root, text="Select a JSON instance from 'data/' and click Solve.", font=("Arial", 11, "bold"), justify=tk.LEFT)
        self.lbl_result.pack(pady=5, padx=15, anchor="w")

        self.plot_frame = tk.Frame(root)
        self.plot_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

    def load_file(self):
        initial_dir = os.path.abspath("data") if os.path.exists("data") else os.getcwd()
        filepath = filedialog.askopenfilename(initialdir=initial_dir, filetypes=[("JSON files", "*.json")])
        if not filepath:
            return
        with open(filepath, "r", encoding="utf-8") as f:
            self.instance_data = json.load(f)
        self.lbl_file.config(text=os.path.basename(filepath), fg="black")
        self.btn_solve.config(state=tk.NORMAL)

    def solve(self):
        if not self.instance_data:
            return
        matrix = self.instance_data["cost_matrix"]
        points = self.instance_data.get("points", [])
        name = self.instance_data.get("name", "TSP Instance")
        n = len(matrix)

        tour, cost = two_opt_tsp(matrix)
        valid = is_valid_tour(n, tour)
        recomputed_cost = tour_cost(matrix, tour)

        info_text = (
            f"Instance: {name} | Nodes: {n} | Asymmetric: {self.instance_data.get('asymmetric', False)}\n"
            f"Heuristic (NN + 2-opt) Cost: {recomputed_cost} | Valid Solution: {valid}\n"
            f"Route: {' -> '.join(map(str, tour + [0]))}"
        )

        # Also compare with Brute Force when n <= 9
        if n <= 9:
            _, bf_cost = brute_force_tsp(matrix)
            info_text += f"  |  Brute-Force Optimum: {bf_cost}"

        self.lbl_result.config(text=info_text)

        if self.canvas:
            self.canvas.get_tk_widget().destroy()

        fig = build_tour_figure(points, tour, recomputed_cost, valid, name)
        self.canvas = FigureCanvasTkAgg(fig, master=self.plot_frame)
        self.canvas.draw()
        self.canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)


if __name__ == "__main__":
    root = tk.Tk()
    app = TSPApp(root)
    root.mainloop()