import heapq

def a_star(graph, heuristic, start, goal):
    queue = [(heuristic[start], start, [start], 0)]
    visited = {}

    while queue:
        f, node, path, g = heapq.heappop(queue)

        if node == goal:
            return path, g

        if node in visited and visited[node] <= g:
            continue

        visited[node] = g

        for neighbor, cost in graph[node]:
            new_g = g + cost
            new_f = new_g + heuristic[neighbor]  # No inf needed
            heapq.heappush(queue, (new_f, neighbor, path + [neighbor], new_g))

    return None, float('inf')


graph = {
    'A': [('B', 1), ('C', 4)],
    'B': [('A', 1), ('C', 2), ('D', 5)],
    'C': [('A', 4), ('B', 2), ('D', 1)],
    'D': [('B', 5), ('C', 1)]
}

heuristic = {
    'A': 3,
    'B': 2,
    'C': 1,
    'D': 0
}

start = 'A'
goal = 'D'

path, cost = a_star(graph, heuristic, start, goal)

print(f"Path: {path}")
print(f"Cost: {cost}")