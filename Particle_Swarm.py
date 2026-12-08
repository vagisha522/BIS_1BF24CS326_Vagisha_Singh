from random import Random

rng = Random(42)


def fitness(x):
    return -x * x + 10 * x


# Parameters: 10 particles, w = 0.7, c1 = 1.5, c2 = 1.5, 100 iterations
x = [rng.uniform(0, 10) for _ in range(10)]
v = [rng.uniform(-1, 1) for _ in x]

pbest = x.copy()
gbest = max(pbest, key=fitness)

for iteration in range(1, 101):
    for i, position in enumerate(x):
        r1, r2 = rng.random(), rng.random()
        cognitive = 1.5 * r1 * (pbest[i] - position)
        social = 1.5 * r2 * (gbest - position)

        # Update velocity and position, clamping position to [0, 10]
        v[i] = 0.7 * v[i] + cognitive + social
        x[i] = max(0, min(10, position + v[i]))

        # Update personal best
        if fitness(x[i]) > fitness(pbest[i]):
            pbest[i] = x[i]

    # Update global best
    gbest = max(pbest, key=fitness)

    if iteration in (1, 50, 100):
        print(f"Iteration {iteration:3}: fitness = {fitness(gbest):.8f}")

print(f"Global best x: {gbest:.6f}")
print(f"Best fitness : {fitness(gbest):.8f}")