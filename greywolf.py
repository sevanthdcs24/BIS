import numpy as np

# ---------------------------------
# Step 1: Objective Function
# ---------------------------------

def fitness(x):
    return -(x - 15)**2 + 225


# ---------------------------------
# Step 2: Parameters
# ---------------------------------

NUM_WOLVES = 30
MAX_ITERATIONS = 100

LOWER_BOUND = 0
UPPER_BOUND = 30


# ---------------------------------
# Step 3: Initialize Population
# ---------------------------------

wolves = np.random.uniform(
    LOWER_BOUND,
    UPPER_BOUND,
    NUM_WOLVES
)


# ---------------------------------
# Main Loop
# ---------------------------------

for iteration in range(MAX_ITERATIONS):

    # Sort wolves by fitness
    wolves = sorted(
        wolves,
        key=fitness,
        reverse=True
    )

    alpha = wolves[0]
    beta = wolves[1]
    delta = wolves[2]

    a = 2 - (
        iteration *
        (2 / MAX_ITERATIONS)
    )

    new_wolves = []

    for wolf in wolves:

        r1 = np.random.random()
        r2 = np.random.random()

        A1 = 2 * a * r1 - a
        C1 = 2 * r2

        D_alpha = abs(
            C1 * alpha - wolf
        )

        X1 = alpha - A1 * D_alpha

        r1 = np.random.random()
        r2 = np.random.random()

        A2 = 2 * a * r1 - a
        C2 = 2 * r2

        D_beta = abs(
            C2 * beta - wolf
        )

        X2 = beta - A2 * D_beta

        r1 = np.random.random()
        r2 = np.random.random()

        A3 = 2 * a * r1 - a
        C3 = 2 * r2

        D_delta = abs(
            C3 * delta - wolf
        )

        X3 = delta - A3 * D_delta

        new_position = (
            X1 + X2 + X3
        ) / 3

        new_position = np.clip(
            new_position,
            LOWER_BOUND,
            UPPER_BOUND
        )

        new_wolves.append(
            new_position
        )

    wolves = np.array(
        new_wolves
    )

# ---------------------------------
# Step 7: Best Solution
# ---------------------------------

wolves = sorted(
    wolves,
    key=fitness,
    reverse=True
)

best_wolf = wolves[0]

print(
    "Optimal Blade Angle:",
    round(best_wolf, 4),
    "degrees"
)

print(
    "Maximum Power:",
    round(fitness(best_wolf), 4)
)