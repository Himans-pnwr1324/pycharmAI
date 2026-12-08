graph = {
    'A': ['B', 'C'],
    'B': ['D', 'E'],
    'C': ['F', 'G'],
    'D': [],
    'E': [],
    'F': [],
    'G': []
}



def DFS(graph, node, visited=None):
    if visited is None:
        visited = []

    if node not in visited:
        visited.append(node)

        for neighbour in graph[node]:
            DFS(graph, neighbour, visited)

    return visited


print("Following is the DFS:")
result = DFS(graph, 'A')
print(" -> ".join(result))

print("\nDFS starting from B:") # can start from any c,d,e f etc...
result = DFS(graph, 'B')
print(" -> ".join(result))

