import random



def power_output(angle):
    return -(angle - 30) ** 2 + 900



NUM_PARTICLES = 20
MAX_ITERATIONS = 100

w = 0.7
c1 = 1.5
c2 = 1.5

LOWER_BOUND = 0
UPPER_BOUND = 60


particles = []
velocities = []

for _ in range(NUM_PARTICLES):

    position = random.uniform(
        LOWER_BOUND,
        UPPER_BOUND
    )

    velocity = random.uniform(-2, 2)

    particles.append(position)
    velocities.append(velocity)

# Personal Best
pbest_positions = particles[:]
pbest_scores = [power_output(x)
                for x in particles]

# Global Best
gbest_position = pbest_positions[
    pbest_scores.index(max(pbest_scores))
]

gbest_score = max(pbest_scores)

# ----------------------------
# Step 4–6: PSO Iteration
# ----------------------------

for iteration in range(MAX_ITERATIONS):

    for i in range(NUM_PARTICLES):

        fitness = power_output(
            particles[i]
        )

        # Update personal best
        if fitness > pbest_scores[i]:

            pbest_scores[i] = fitness
            pbest_positions[i] = particles[i]

        # Update global best
        if fitness > gbest_score:

            gbest_score = fitness
            gbest_position = particles[i]

    # Update velocity and position
    for i in range(NUM_PARTICLES):

        r1 = random.random()
        r2 = random.random()

        cognitive_velocity = (
            c1 * r1 *
            (pbest_positions[i]
            - particles[i])
        )

        social_velocity = (
            c2 * r2 *
            (gbest_position
            - particles[i])
        )

        velocities[i] = (
            w * velocities[i]
            + cognitive_velocity
            + social_velocity
        )

        particles[i] += velocities[i]

        # Keep within bounds
        particles[i] = max(
            LOWER_BOUND,
            min(
                particles[i],
                UPPER_BOUND
            )
        )


print("Best Solar Panel Angle:",
      round(gbest_position, 2),
      "degrees")

print("Maximum Power Output:",
      round(gbest_score, 2))