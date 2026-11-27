import random



cities = {
    0: (0, 0),
    1: (2, 4),
    2: (5, 3),
    3: (6, 7),
    4: (8, 2),
    5: (1, 7)
}



POPULATION_SIZE = 50
GENERATIONS = 100
MUTATION_RATE = 0.1



def distance(city1, city2):
    x1, y1 = cities[city1]
    x2, y2 = cities[city2]

    return ((x1 - x2)**2 + (y1 - y2)**2)**0.5



def total_distance(route):

    total = 0

    for i in range(len(route)):
        current_city = route[i]
        next_city = route[(i + 1) % len(route)]

        total += distance(current_city, next_city)

    return total



def create_population(size):

    population = []

    city_list = list(cities.keys())

    for _ in range(size):
        individual = city_list[:]
        random.shuffle(individual)
        population.append(individual)

    return population


def fitness(route):

    return 1 / total_distance(route)



def selection(population):

    population.sort(key=lambda x: fitness(x),
                    reverse=True)

    return population[:10]


def crossover(parent1, parent2):

    start = random.randint(0, len(parent1)-2)
    end = random.randint(start+1, len(parent1)-1)

    child = [-1] * len(parent1)

    child[start:end] = parent1[start:end]

    pointer = 0

    for gene in parent2:

        if gene not in child:

            while child[pointer] != -1:
                pointer += 1

            child[pointer] = gene

    return child


def mutate(route):

    if random.random() < MUTATION_RATE:

        i, j = random.sample(range(len(route)), 2)

        route[i], route[j] = route[j], route[i]

    return route



population = create_population(
    POPULATION_SIZE
)

best_route = None
best_distance = float('inf')

for generation in range(GENERATIONS):

    selected = selection(population)

    new_population = selected[:]

    while len(new_population) < POPULATION_SIZE:

        parent1, parent2 = random.sample(selected, 2)

        child = crossover(parent1, parent2)

        child = mutate(child)

        new_population.append(child)

    population = new_population

    current_best = min(
        population,
        key=total_distance
    )

    current_distance = total_distance(
        current_best
    )

    if current_distance < best_distance:

        best_distance = current_distance
        best_route = current_best



print("Best Route:", best_route)
print("Minimum Distance:",
      round(best_distance, 2))