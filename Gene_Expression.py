from random import Random

rng = Random(42)
HEAD, TAIL = 4, 5
terminals = (-2.0, -0.71, -0.25, 0.12, 0.39, 0.83, 1.7)
ops = ("+", "-", "*")


def symbol(i):
    return rng.choice(ops + terminals if i < HEAD else terminals)


def express(gene):
    children = {}
    cursor = 1
    i = 0
    while i < cursor:
        if gene[i] in ops:
            children[i] = (cursor, cursor + 1)
            cursor += 2
        i += 1

    def evaluate(i):
        op = gene[i]
        if i not in children:
            return op, f"({op})" if op < 0 else str(op)
        left, right = children[i]
        a, sa = evaluate(left)
        b, sb = evaluate(right)
        value = a + b if op == "+" else a - b if op == "-" else a * b
        return value, f"({sa} {op} {sb})"

    return evaluate(0)


def fitness(gene):
    return express(gene)[0] ** 2


length = HEAD + TAIL
population = [[symbol(i) for i in range(length)] for _ in range(24)]

for _ in range(60):
    # Elitism: carry forward the best individual (lowest fitness)
    next_population = [min(population, key=fitness)]

    while len(next_population) < len(population):
        # Tournament selection (size 3) for two parents
        p, q = (min(rng.sample(population, 3), key=fitness) for _ in range(2))
        cut = rng.randrange(1, length)
        child = p[:cut] + q[cut:]
        next_population.append([symbol(i) if rng.random() < 0.1 else g for i, g in enumerate(child)])

    population = next_population

best = min(population, key=fitness)
x, expression = express(best)
print(f"Expressed gene: {expression}")
print(f"Best x: {x + 0.0:.8f}")
print(f"Minimum fitness: {fitness(best):.6e}")