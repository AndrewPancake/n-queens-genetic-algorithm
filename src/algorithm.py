import random
from src.population import generate_population, calculate_fitness
from src.operators import order_crossover, inversion_mutation


def tournament_selection(population: list, fitnesses: list, k: int = 3) -> list:
    selected_indices = random.sample(range(len(population)), k)
    best_idx = min(selected_indices, key=lambda idx: fitnesses[idx])
    return population[best_idx]


def run_genetic_algorithm(n_queens: int, pop_size: int, max_generations: int, cx_rate: float, mut_rate: float):
    population = generate_population(pop_size, n_queens)
    history_best = []
    history_avg = []

    for generation in range(max_generations):
        fitnesses = [calculate_fitness(ind) for ind in population]

        min_fitness = min(fitnesses)
        avg_fitness = sum(fitnesses) / len(fitnesses)

        history_best.append(min_fitness)
        history_avg.append(avg_fitness)

        best_idx = fitnesses.index(min_fitness)
        best_individual = population[best_idx]

        if min_fitness == 0:
            return best_individual, generation, history_best, history_avg

        new_population = [best_individual]

        while len(new_population) < pop_size:
            parent1 = tournament_selection(population, fitnesses)
            parent2 = tournament_selection(population, fitnesses)

            if random.random() < cx_rate:
                child1, child2 = order_crossover(parent1, parent2)
            else:
                child1, child2 = parent1[:], parent2[:]

            child1 = inversion_mutation(child1, mut_rate)
            child2 = inversion_mutation(child2, mut_rate)

            new_population.extend([child1, child2])

        population = new_population[:pop_size]

    fitnesses = [calculate_fitness(ind) for ind in population]
    best_individual = population[fitnesses.index(min(fitnesses))]
    return best_individual, max_generations, history_best, history_avg