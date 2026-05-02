import random
import math
import time
import os

# Grid settings
GRID_SIZE = 10
START = (0, 0)
GOAL = (9, 9)

MOVES = ["up", "down", "left", "right"]

POP_SIZE = 50
GEN_LENGTH = 25
GENERATIONS = 50
MUTATION_RATE = 0.1

# Move function
def move(pos, step):
    x, y = pos
    if step == "up":
        y = max(0, y - 1)
    elif step == "down":
        y = min(GRID_SIZE - 1, y + 1)
    elif step == "left":
        x = max(0, x - 1)
    elif step == "right":
        x = min(GRID_SIZE - 1, x + 1)
    return (x, y)

# Fitness
def fitness(path):
    pos = START
    for step in path:
        pos = move(pos, step)
    distance = math.dist(pos, GOAL)
    return 1 / (distance + 1)

# Create random path
def create_individual():
    return [random.choice(MOVES) for _ in range(GEN_LENGTH)]

# Selection
def selection(pop):
    pop.sort(key=lambda x: fitness(x), reverse=True)
    return pop[:POP_SIZE // 2]

# Crossover
def crossover(p1, p2):
    point = random.randint(0, GEN_LENGTH - 1)
    return p1[:point] + p2[point:]

# Mutation
def mutate(ind):
    for i in range(len(ind)):
        if random.random() < MUTATION_RATE:
            ind[i] = random.choice(MOVES)
    return ind

# Draw grid in terminal
def draw_grid(path, generation, fitness_score):
    grid = [["." for _ in range(GRID_SIZE)] for _ in range(GRID_SIZE)]

    # mark start and goal
    grid[START[1]][START[0]] = "S"
    grid[GOAL[1]][GOAL[0]] = "G"

    pos = START
    for step in path:
        pos = move(pos, step)
        if pos != GOAL:
            grid[pos[1]][pos[0]] = "*"

    # clear screen
    os.system("cls" if os.name == "nt" else "clear")

    print(f"Generation: {generation}")
    print(f"Fitness: {fitness_score:.3f}\n")

    for row in grid:
        print(" ".join(row))

# Initialize population
population = [create_individual() for _ in range(POP_SIZE)]

# Run algorithm
for generation in range(GENERATIONS):

    population = selection(population)

    new_pop = []
    while len(new_pop) < POP_SIZE:
        p1 = random.choice(population)
        p2 = random.choice(population)

        child = crossover(p1, p2)
        child = mutate(child)

        new_pop.append(child)

    population = new_pop

    best = max(population, key=lambda x: fitness(x))
    best_fit = fitness(best)

    draw_grid(best, generation, best_fit)

    time.sleep(0.2)

print("\nFinal Best Path Complete!") 