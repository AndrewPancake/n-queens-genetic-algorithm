import random


def order_crossover(parent1: list, parent2: list) -> tuple:
    size = len(parent1)
    start, end = sorted(random.sample(range(size), 2))

    child1 = [-1] * size
    child2 = [-1] * size

    child1[start:end] = parent1[start:end]
    child2[start:end] = parent2[start:end]

    def fill_child(child, parent):
        used = set(child[start:end])
        missing = size - len(used)
        p_idx = end
        c_idx = end
        while missing:
            gene = parent[p_idx % size]
            if gene not in used:
                child[c_idx % size] = gene
                used.add(gene)
                c_idx += 1
                missing -= 1
            p_idx += 1

    fill_child(child1, parent2)
    fill_child(child2, parent1)

    return child1, child2


def inversion_mutation(individual: list, mutation_rate: float) -> list:
    # Z prawdopodobienstwem mutation_rate losujemy dwa punkty ciecia,
    # odcinamy wycinek [start, end] i wstawiamy go w odwroconej kolejnosci.
    if random.random() < mutation_rate:
        start, end = sorted(random.sample(range(len(individual)), 2))
        individual[start:end + 1] = individual[start:end + 1][::-1]
    return individual