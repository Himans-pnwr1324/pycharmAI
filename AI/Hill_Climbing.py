def objective_function(x):
    return -x**2 + 6*x

def hill_climbing(start, step_size=1):
    current = start
    current_value = objective_function(current)
    iterations = 0

    while True:
        left = current - step_size
        right = current + step_size
        left_value = objective_function(left)
        right_value = objective_function(right)

        if left_value > current_value:
            current = left
            current_value = left_value
            iterations += 1
        elif right_value > current_value:
            current = right
            current_value = right_value
            iterations += 1
        else:
            break

    print(f"Total moves: {iterations}")
    return current, current_value

start = 0
best_x, best_value = hill_climbing(start)
print("Maximum found at x =", best_x)
print("Maximum value f(x) =", best_value)