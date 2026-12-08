from random import Random

rng = Random(42)
SIZE, STEPS = 5, 80


def fitness(x):
    return x * x


def update_cell(grid, row, col, step):
    # Von Neumann neighborhood (self + up, down, left, right) with wrap-around
    neighbors = [
        (row, col),
        (row - 1, col),
        (row + 1, col),
        (row, col - 1),
        (row, col + 1),
    ]
    leader = min((grid[r % SIZE][c % SIZE] for r, c in neighbors), key=fitness)
    noise = rng.gauss(0, 0.5 / (step + 1))
    trial = max(-5, min(5, (grid[row][col] + leader) / 2 + noise))
    return min(grid[row][col], trial, key=fitness)


cells = [[rng.uniform(-5, 5) for _ in range(SIZE)] for _ in range(SIZE)]

for step in range(1, STEPS + 1):
    # Synchronous update: all cells read the same old grid before the new grid replaces it
    cells = [[update_cell(cells, r, c, step) for c in range(SIZE)] for r in range(SIZE)]
    best = min((x for row in cells for x in row), key=fitness)

    if step in (1, 40, 80):
        print(f"Step {step:2}: best fitness = {fitness(best):.3e}")

print(f"Best x: {best:.8f}")
print(f"Minimum fitness: {fitness(best):.6e}")