import heapq
# priority Queue = pq
def best_for_search(graph,start,goal,heuristic):
    pq = []
    heapq.heappush(pq,(heuristic[start],start))
    visited = set()
    parent = {start:None}

    while pq:
        h_value,current = heapq.heappop(pq)
        if current in visited:
            continue
        print(f"Expanding: {current}")
        visited.add(current)
        if current == goal:
            print("Goal Found")
            break
        for neighbor in graph[current]:
            if neighbor in visited:
                heapq.heappush(pq,(heuristic[neighbor],neighbor))
            if neighbor not in parent:
                parent[neighbor] = current

        # reconstruct path after goal is found
        path = []
        node = goal
        while node is not None:
            path.append(node)
            node = parent[node]
            path.reverse()
            return path

graph = {
    'A':['B','C'],
    'B':['D','E'],
    'C':['F'],
    'D':[],
    'E':[],
    'F':[]
}
heuristic ={
    'A':6,
    'B':4,
    'C':3,
    'D':5,
    'E':2,
    'F':0
}
start = 0
goal = 0
path = best_for_search(graph,start.start, goal, heuristic)
print("path: ", path)