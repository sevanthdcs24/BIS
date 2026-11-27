import numpy as np



def fitness(x):
    return -(x - 50) ** 2 + 2500




GRID_SIZE = 5
ITERATIONS = 100

LOWER_BOUND = 0
UPPER_BOUND = 100




grid = np.random.uniform(
    LOWER_BOUND,
    UPPER_BOUND,
    (GRID_SIZE, GRID_SIZE)
)




def get_neighbors(grid, row, col):

    neighbors = []

    rows = len(grid)
    cols = len(grid[0])

    for i in range(max(0, row - 1),
                   min(rows, row + 2)):

        for j in range(max(0, col - 1),
                       min(cols, col + 2)):

            if i != row or j != col:
                neighbors.append(
                    grid[i][j]
                )

    return neighbors


# -----------------------------------
# Step 4-6:
# Cellular Evolution
# -----------------------------------

best_solution = None
best_fitness = -float('inf')

for iteration in range(ITERATIONS):

    new_grid = grid.copy()

    for i in range(GRID_SIZE):

        for j in range(GRID_SIZE):

            current = grid[i][j]

            neighbors = get_neighbors(
                grid,
                i,
                j
            )

            best_neighbor = max(
                neighbors,
                key=fitness
            )

            # Update Rule
            updated = (
                current +
                best_neighbor
            ) / 2

            updated += np.random.uniform(
                -1,
                1
            )

            updated = np.clip(
                updated,
                LOWER_BOUND,
                UPPER_BOUND
            )

            new_grid[i][j] = updated

            if fitness(updated) > best_fitness:

                best_fitness = fitness(
                    updated
                )

                best_solution = updated

    grid = new_grid




print(
    "Optimal Irrigation Level:",
    round(best_solution, 4)
)

print(
    "Maximum Crop Yield:",
    round(best_fitness, 4)
)