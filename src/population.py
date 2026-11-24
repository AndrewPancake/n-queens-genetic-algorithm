import random

def create_individual(n: int) -> list:
    individual = list(range(n))
    random.shuffle(individual)
    return individual

def generate_population(pop_size: int, n_queens: int) -> list:
    return [create_individual(n_queens) for _ in range(pop_size)]

def calculate_fitness(chromosome: list) -> int:
    # Dwa hetmany bija sie po skosie, gdy maja ten sam (wiersz - kolumna) lub (wiersz + kolumna).
    # Liczymy hetmany na kazdej przekatnej i sumujemy pary k*(k-1)/2 -> O(N) zamiast O(N^2).
    diag_main = {}
    diag_anti = {}
    for col, row in enumerate(chromosome):
        d1 = row - col
        d2 = row + col
        diag_main[d1] = diag_main.get(d1, 0) + 1
        diag_anti[d2] = diag_anti.get(d2, 0) + 1
    conflicts = 0
    for k in diag_main.values():
        conflicts += k * (k - 1) // 2
    for k in diag_anti.values():
        conflicts += k * (k - 1) // 2
    return conflicts