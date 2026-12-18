def dfs_recursive(node, adj, visited):
    # Mark the current node as visited and print it
    visited[node] = True
    print(node, end=" ")
    
    # Recur for all unvisited adjacent vertices
    for neighbor in adj[node]:
        if not visited[neighbor]:
            dfs_recursive(neighbor, adj, visited)

def dfs_iterative(start, adj):
    visited = [False] * len(adj)
    stack = [start]
    visited[start] = True
    
    while stack:
        curr = stack.pop()
        print(curr, end=" ")
        
        # Push unvisited neighbors in reverse order to match recursive traversal
        for neighbor in reversed(adj[curr]):
            if not visited[neighbor]:
                visited[neighbor] = True
                stack.append(neighbor)

# Example Usage:
# Graph: 0 -- 1, 0 -- 2, 1 -- 3, 2 -- 4
adj = [[1, 2], [3], [4], [], []]  # Neighbors of 0, Neighbors of 1, Neighbors of 2, Neighbors of 3, Neighbors of 4

print("Recursive DFS:", end=" ")
dfs_recursive(0, adj, [False] * len(adj))  # Output: 0 1 3 2 4

print("\nIterative DFS:", end=" ")
dfs_iterative(0, adj)                      # Output: 0 1 3 2 4
