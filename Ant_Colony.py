from random import Random

rng = Random(42)

cities = "ABCD"
distance = [
    [0, 40, 25, 35],
    [40, 0, 30, 25],
    [25, 30, 0, 50],
    [35, 25, 50, 0],
]
n = len(cities)

# Parameters: 10 ants, alpha = 1, beta = 2, evaporation rate = 0.5, initial pheromone = 0.1
pheromone = [[0.1] * n for _ in range(n)]
best_length = float("inf")
best_tour = []

for iteration in range(1, 41):
    tours = []

    for _ in range(10):
        start = rng.randrange(n)
        tour = [start]
        unvisited = [j for j in range(n) if j != start]

        while unvisited:
            i = tour[-1]
            # Probability weights: (pheromone ** alpha) * ((1 / distance) ** beta), with alpha=1, beta=2
            weights = [pheromone[i][j] / distance[i][j] ** 2 for j in unvisited]
            city = rng.choices(unvisited, weights=weights)[0]
            unvisited.remove(city)
            tour.append(city)

        # Return to starting city and calculate total tour distance
        tour.append(start)
        length = sum(distance[a][b] for a, b in zip(tour, tour[1:]))
        tours.append((tour, length))

        if length < best_length:
            best_tour, best_length = tour, length

    # Evaporate pheromone on all paths (evaporation rate = 0.5 -> retain 0.5)
    for row in pheromone:
        for j in range(n):
            row[j] *= 0.5

    # Deposit pheromone inversely proportional to tour length (symmetric update)
    for tour, length in tours:
        for a, b in zip(tour, tour[1:]):
            pheromone[a][b] += 1 / length
            pheromone[b][a] += 1 / length

# Rotate the cycle so it starts and ends at city 'A' (index 0)
cycle = best_tour[:-1]
pivot = cycle.index(0)
cycle = cycle[pivot:] + cycle[:pivot] + [0]

print("Best route   : " + " -> ".join(cities[i] for i in cycle))
print(f"Total distance: {best_length} km")