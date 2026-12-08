import heapq

# GREEDY BEST-FIRST SEARCH - NO WEIGHTS IN GRAPH
def greedy_best_first(graph, heuristic, start, goal):
    # Queue stores: (heuristic_value, node, path)
    queue = [(heuristic[start], start, [start])]
    visited = set()

    while queue:
        h_value, node, path = heapq.heappop(queue)

        if node == goal:
            return path

        if node in visited:
            continue

        visited.add(node)

        # Graph has NO weights - just neighbors
        for neighbor in graph[node]:
            if neighbor not in visited:
                heapq.heappush(queue, (heuristic[neighbor], neighbor, path + [neighbor]))

    return None


# TEST GREEDY BEST-FIRST
graph_greedy = {
    'A': ['B', 'C'],
    'B': ['D', 'E'],
    'C': ['F'],
    'D': [],
    'E': [],
    'F': []
}

heuristic_greedy = {
    'A': 6,
    'B': 4,
    'C': 3,
    'D': 5,
    'E': 2,
    'F': 0
}

start = 'A'
goal = 'F'

path = greedy_best_first(graph_greedy, heuristic_greedy, start, goal)
print(f"Greedy Best-First Path: {path}")