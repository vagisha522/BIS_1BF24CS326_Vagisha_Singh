from random import Random

rng = Random(42)


def fitness(p):
    # Two-variable sphere function: x^2 + y^2 (to be minimized)
    return sum(x * x for x in p)


def update(wolf, leaders, a):
    result = []
    for i, x in enumerate(wolf):
        estimates = []
        for leader in leaders:
            A = 2 * a * rng.random() - a
            C = 2 * rng.random()
            distance = abs(C * leader[i] - x)
            estimates.append(leader[i] - A * distance)
        # Average positions guided by alpha, beta, and delta leaders, clamped to [-5, 5]
        result.append(max(-5, min(5, sum(estimates) / 3)))
    return tuple(result)


wolves = [tuple(rng.uniform(-5, 5) for _ in range(2)) for _ in range(12)]
best = min(wolves, key=fitness)

for iteration in range(1, 81):
    # Parameter 'a' decreases linearly from 2 down to 0 over 80 iterations
    a = 2 * (80 - iteration) / 79
    leaders = sorted(wolves, key=fitness)[:3]
    wolves = [update(wolf, leaders, a) for wolf in wolves]
    alpha = min(wolves, key=fitness)
    best = min(best, alpha, key=fitness)

    if iteration in (1, 40, 80):
        print(f"Iteration {iteration:2}: alpha = {fitness(alpha):.3e}")

print(f"Best (x, y): ({best[0]:.6e}, {best[1]:.6e})")
print(f"Minimum fitness: {fitness(best):.6e}")