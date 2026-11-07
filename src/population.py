import random

def create_individual(n: int) -> list:
    individual = list(range(n))
    random.shuffle(individual)
    return individual

def generate_population(pop_size: int, n_queens: int) -> list:
    return [create_individual(n_queens) for _ in range(pop_size)]

def calculate_fitness(chromosome: list) -> int:
    n = len(chromosome)
    conflicts = 0
    for i in range(n):
        for j in range(i + 1, n):
            if abs(chromosome[i] - chromosome[j]) == abs(i - j):
                conflicts += 1
    return conflicts