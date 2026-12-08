from random import Random

rng = Random(42)


def fitness(x):
    return -x * x + 10 * x


def select_parent(population):
    # Tournament selection of size 3
    return max(rng.sample(population, 3), key=fitness)


# Parameters: population size = 10, crossover = 0.8, mutation = 0.1, generations = 100
population = [rng.uniform(0, 10) for _ in range(10)]

for generation in range(1, 101):
    # Elitism: carry forward the best individual from the current population
    next_population = [max(population, key=fitness)]

    while len(next_population) < len(population):
        a, b = (select_parent(population) for _ in range(2))

        # Crossover (probability = 0.8)
        child = (a + b) / 2 if rng.random() < 0.8 else a

        # Mutation (probability = 0.1)
        if rng.random() < 0.1:
            child += rng.gauss(0, 0.5)

        # Keep individual within bounds [0, 10]
        next_population.append(max(0, min(10, child)))

    population = next_population

    if generation in (1, 50, 100):
        best_in_gen = max(population, key=fitness)
        print(f"Generation {generation:3}: fitness = {fitness(best_in_gen):.8f}")

best = max(population, key=fitness)
print(f"Best x       : {best:.6f}")
print(f"Best fitness : {fitness(best):.8f}")