from collections import deque

def bfs(graph, start):
    visited = set([start])
    q = deque([start])

    while q:
        curr = q.popleft()
        print(curr, end=" ")

        for neighbor in graph[curr]:
            if neighbor not in visited:
                visited.add(neighbor)
                q.append(neighbor)

# Example Usage (Adjacency List)
graph = {
    0: [1, 2],
    1: [0, 3, 4],
    2: [0, 5],
    3: [1],
    4: [1],
    5: [2]
}   

bfs(graph, 0)  # Output: 0 1 2 3 4 5
