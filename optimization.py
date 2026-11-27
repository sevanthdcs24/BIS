import random


productivity = [8, 6, 9, 7, 5]



POP_SIZE = 20
NUM_GENES = len(productivity)

MUTATION_RATE = 0.1
CROSSOVER_RATE = 0.8

GENERATIONS = 100



def create_individual():

    return [
        random.randint(0, 1)
        for _ in range(NUM_GENES)
    ]

population = [
    create_individual()
    for _ in range(POP_SIZE)
]



def express_gene(chromosome):

    expressed_solution = []

    for i, gene in enumerate(chromosome):

        if gene == 1:
            expressed_solution.append(i)

    return expressed_solution


def fitness(chromosome):

    solution = express_gene(chromosome)

    total = 0

    for idx in solution:
        total += productivity[idx]

    return total



def selection(population):

    population.sort(
        key=fitness,
        reverse=True
    )

    return population[:5]


def crossover(parent1, parent2):

    if random.random() > CROSSOVER_RATE:
        return parent1[:]

    point = random.randint(
        1,
        NUM_GENES - 1
    )

    child = (
        parent1[:point] +
        parent2[point:]
    )

    return child



def mutate(chromosome):

    for i in range(NUM_GENES):

        if random.random() < MUTATION_RATE:

            chromosome[i] = \
            1 - chromosome[i]

    return chromosome


best_solution = None
best_score = -1

for generation in range(GENERATIONS):

    selected = selection(population)

    new_population = selected[:]

    while len(new_population) < POP_SIZE:

        parent1 = random.choice(selected)
        parent2 = random.choice(selected)

        child = crossover(
            parent1,
            parent2
        )

        child = mutate(child)

        new_population.append(child)

    population = new_population

    current_best = max(
        population,
        key=fitness
    )

    current_score = fitness(
        current_best
    )

    if current_score > best_score:

        best_score = current_score
        best_solution = current_best[:]


print("Best Chromosome:")
print(best_solution)

print("\nSelected Employees:")

selected = express_gene(best_solution)

for emp in selected:

    print(
        f"Employee {emp+1}"
    )

print(
    "\nMaximum Productivity:",
    best_score
)