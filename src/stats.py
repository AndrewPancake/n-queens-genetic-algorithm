import numpy as np
import matplotlib.pyplot as plt
from src.algorithm import run_genetic_algorithm
from src.population import calculate_fitness


def run_experiments(n_queens: int, pop_size: int, max_gen: int, cx_rate: float, mut_rate: float, runs: int,
                    filename: str):
    final_conflicts = []
    best_overall_history = None
    best_overall_conflicts = float('inf')

    for i in range(runs):
        best_sol, gen, hist_best, hist_avg = run_genetic_algorithm(
            n_queens, pop_size, max_gen, cx_rate, mut_rate
        )
        conflicts = calculate_fitness(best_sol)
        final_conflicts.append(conflicts)

        if conflicts < best_overall_conflicts:
            best_overall_conflicts = conflicts
            best_overall_history = (hist_best, hist_avg)

    print(f"--- N={n_queens}, Pop={pop_size}, Mut={mut_rate} ---")
    print(f"Min: {np.min(final_conflicts)}")
    print(f"Max: {np.max(final_conflicts)}")
    print(f"Srednia: {np.mean(final_conflicts):.2f}")
    print(f"Odchylenie: {np.std(final_conflicts):.2f}\n")

    plt.figure(figsize=(10, 6))
    plt.plot(best_overall_history[0], label='Najlepszy', color='blue')
    plt.plot(best_overall_history[1], label='Srednia', color='orange')
    plt.title(f'N={n_queens}, Pop={pop_size}, Mut={mut_rate}')
    plt.xlabel('Pokolenie')
    plt.ylabel('Konflikty')
    plt.legend()
    plt.grid(True)
    plt.savefig(filename)
    plt.close()