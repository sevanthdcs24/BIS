import random
import math



cities = {
    0: (0, 0),
    1: (2, 6),
    2: (5, 4),
    3: (7, 8),
    4: (8, 2),
    5: (1, 9)
}

num_cities = len(cities)



distance_matrix = [
    [0 for _ in range(num_cities)]
    for _ in range(num_cities)
]

for i in range(num_cities):
    for j in range(num_cities):

        x1, y1 = cities[i]
        x2, y2 = cities[j]

        distance_matrix[i][j] = math.sqrt(
            (x1 - x2) ** 2 +
            (y1 - y2) ** 2
        )



NUM_ANTS = 20
ITERATIONS = 100

ALPHA = 1      
BETA = 2       

RHO = 0.5      
Q = 100

# Initial pheromone
pheromone = [
    [1.0 for _ in range(num_cities)]
    for _ in range(num_cities)
]


def route_length(route):

    total = 0

    for i in range(len(route)-1):
        total += distance_matrix[
            route[i]
        ][
            route[i+1]
        ]

    total += distance_matrix[
        route[-1]
    ][
        route[0]
    ]

    return total


def construct_route():

    start = random.randint(
        0,
        num_cities-1
    )

    route = [start]

    unvisited = set(
        range(num_cities)
    )

    unvisited.remove(start)

    while unvisited:

        current = route[-1]

        probabilities = []
        total_prob = 0

        for city in unvisited:

            tau = pheromone[current][city]

            eta = (
                1 /
                distance_matrix[current][city]
            )

            prob = (
                tau ** ALPHA
            ) * (
                eta ** BETA
            )

            probabilities.append(
                (city, prob)
            )

            total_prob += prob

        r = random.uniform(
            0,
            total_prob
        )

        cumulative = 0

        for city, prob in probabilities:

            cumulative += prob

            if cumulative >= r:

                next_city = city
                break

        route.append(next_city)
        unvisited.remove(next_city)

    return route


def update_pheromones(routes):

    global pheromone

   

    for i in range(num_cities):
        for j in range(num_cities):

            pheromone[i][j] *= (
                1 - RHO
            )

    # Deposit pheromone

    for route in routes:

        length = route_length(route)

        deposit = Q / length

        for i in range(len(route)-1):

            city1 = route[i]
            city2 = route[i+1]

            pheromone[city1][city2] += deposit
            pheromone[city2][city1] += deposit



best_route = None
best_length = float('inf')

for iteration in range(ITERATIONS):

    all_routes = []

    for ant in range(NUM_ANTS):

        route = construct_route()

        all_routes.append(route)

        length = route_length(route)

        if length < best_length:

            best_length = length
            best_route = route

    update_pheromones(all_routes)



print("Best Route:")
print(best_route)

print(
    "Minimum Distance:",
    round(best_length, 2)
)