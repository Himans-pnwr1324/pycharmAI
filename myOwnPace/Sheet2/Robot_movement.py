import math

x = 0
y = 0

while True:
    move = input()

    if move == "!":
        break

    direction, steps = move.split()
    steps = int(steps)

    if direction == "UP":
        y += steps
    elif direction == "DOWN":
        y -= steps
    elif direction == "LEFT":
        x -= steps
    elif direction == "RIGHT":
        x += steps

# Distance formula
distance = math.sqrt(x * x + y * y)

# Print nearest integer
print(round(distance))

# For input:
# UP 5
# DOWN 3
# LEFT 3
# RIGHT 2
# !
#
# Iteration 1: UP 5    → (0, 0) → (0, 5)
# Iteration 2: DOWN 3  → (0, 5) → (0, 2)
# Iteration 3: LEFT 3  → (0, 2) → (-3, 2)
# Iteration 4: RIGHT 2 → (-3, 2) → (-1, 2)
# Iteration 5: !       → STOP
#
# Final position: (-1, 2)
# Distance = √((-1)² + 2²) = √(1 + 4) = √5 = 2.236
# Rounded to nearest integer = 2
# Output: 2