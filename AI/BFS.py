from collections import deque  # import deque for fast queue operations (FIFO)

visited = []  # list to store visited nodes
graph = {  # adjacency list representation of graph
    '5': ['3', '7'],
    '3': ['2', '4'],
    '7': ['8'],
    '2': [],
    '4': ['8'],
    '8': []
}

def BFS(visited, graph, node):  # BFS function with visited list, graph and start node
    visited.append(node)  # mark starting node as visited
    queue = deque([node])  # create queue and insert starting node

    while queue:  # loop runs until queue becomes empty
        m = queue.popleft()  # remove first element (FIFO)
        print(m, end=" ")  # print current node

        for neighbour in graph[m]:  # check all adjacent nodes
            if neighbour not in visited:  # if neighbour not visited
                visited.append(neighbour)  # mark neighbour visited
                queue.append(neighbour)  # add neighbour to queue


print("Following is the BFS")  # print heading
BFS(visited, graph, '5')  # call BFS starting from node '5'
print("\nFINAL PATH:", " -> ".join(visited))  # print full traversal path