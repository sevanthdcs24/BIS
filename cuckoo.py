import numpy as np
import random
import math

# --------------------------
# Objective Function
# f(x) = x²
# Minimum at x = 0
# --------------------------

def fitness(x):
    return x**2


# --------------------------
# Levy Flight
# --------------------------

def levy_flight(beta=1.5):

    sigma = (
        math.gamma(1 + beta)
        * math.sin(math.pi * beta / 2)
        /
        (
            math.gamma((1 + beta) / 2)
            * beta
            * 2 ** ((beta - 1) / 2)
        )
    ) ** (1 / beta)

    u = np.random.normal(0, sigma)
    v = np.random.normal(0, 1)

    step = u / (abs(v) ** (1 / beta))

    return step


# --------------------------
# Parameters
# --------------------------

num_nests = 25
iterations = 100
pa = 0.25

lower_bound = -10
upper_bound = 10


# --------------------------
# Initial Nests
# --------------------------

nests = np.random.uniform(
    lower_bound,
    upper_bound,
    num_nests
)

best_nest = nests[0]
best_fitness = fitness(best_nest)


# --------------------------
# Main Loop
# --------------------------

for generation in range(iterations):

    for i in range(num_nests):

        step = levy_flight()

        new_solution = (
            nests[i]
            + 0.01 * step
        )

        new_solution = np.clip(
            new_solution,
            lower_bound,
            upper_bound
        )

        if fitness(new_solution) < fitness(nests[i]):
            nests[i] = new_solution

    # Abandon some nests

    for i in range(num_nests):

        if random.random() < pa:

            nests[i] = np.random.uniform(
                lower_bound,
                upper_bound
            )

    # Find best nest

    current_best = min(
        nests,
        key=fitness
    )

    current_fitness = fitness(
        current_best
    )

    if current_fitness < best_fitness:

        best_fitness = current_fitness
        best_nest = current_best

    print(
        f"Generation {generation + 1}: "
        f"Best Fitness = {best_fitness:.6f}"
    )

# --------------------------
# Result
# --------------------------

print("\nBest Solution Found:")
print("x =", round(best_nest, 6))
print("Fitness =", round(best_fitness, 6))