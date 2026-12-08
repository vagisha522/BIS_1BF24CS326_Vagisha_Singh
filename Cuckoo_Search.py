from math import gamma, pi, sin
from random import Random

rng = Random(42)


def fitness(p):
    # Two-variable sphere function: x^2 + y^2 (to be minimized)
    return sum(x * x for x in p)


def random_nest():
    return tuple(rng.uniform(-5, 5) for _ in range(2))


def levy_step():
    beta = 1.5
    numerator = gamma(1 + beta) * sin(pi * beta / 2)
    denominator = gamma((1 + beta) / 2) * beta * 2 ** ((beta - 1) / 2)
    sigma = (numerator / denominator) ** (1 / beta)
    u, v = rng.gauss(0, sigma), rng.gauss(0, 1)
    return u / max(abs(v), 1e-12) ** (1 / beta)


nests = [random_nest() for _ in range(20)]

for iteration in range(1, 201):
    # Choose origin: best nest with probability 0.4, otherwise a random nest
    origin = min(nests, key=fitness) if rng.random() < 0.4 else rng.choice(nests)
    scale = 0.25 / (iteration**0.65)

    # Generate trial solution via Lévy flight and clamp within [-5, 5]
    trial = tuple(max(-5, min(5, x + scale * levy_step())) for x in origin)

    # Random nest replacement if trial is better
    j = rng.randrange(len(nests))
    if fitness(trial) < fitness(nests[j]):
        nests[j] = trial

    # Abandon a quarter (pa = 0.25) of the worst nests and reinitialize randomly
    nests.sort(key=fitness)
    abandoned = len(nests) // 4
    nests[-abandoned:] = [random_nest() for _ in range(abandoned)]

    best = min(nests, key=fitness)
    if iteration in (1, 100, 200):
        print(f"Iteration {iteration:3}: fitness = {fitness(best):.3e}")

print(f"Best (x, y): ({best[0]:.6f}, {best[1]:.6f})")
print(f"Minimum fitness: {fitness(best):.6e}")