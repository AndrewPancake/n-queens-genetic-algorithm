import random


def order_crossover(parent1: list, parent2: list) -> tuple:
    size = len(parent1)
    start, end = sorted(random.sample(range(size), 2))

    child1 = [-1] * size
    child2 = [-1] * size

    child1[start:end] = parent1[start:end]
    child2[start:end] = parent2[start:end]

    def fill_child(child, parent):
        p_idx = end
        c_idx = end
        while -1 in child:
            if parent[p_idx % size] not in child:
                child[c_idx % size] = parent[p_idx % size]
                c_idx += 1
            p_idx += 1

    fill_child(child1, parent2)
    fill_child(child2, parent1)

    return child1, child2


def swap_mutation(individual: list, mutation_rate: float) -> list:
    if random.random() < mutation_rate:
        idx1, idx2 = random.sample(range(len(individual)), 2)
        individual[idx1], individual[idx2] = individual[idx2], individual[idx1]
    return individual