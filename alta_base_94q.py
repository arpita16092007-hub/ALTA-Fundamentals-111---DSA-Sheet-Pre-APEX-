class Solution:
    def isCycle(self, V, edges):
        # Build adjacency list
        adj = [[] for _ in range(V)]
        for u, v in edges:
            adj[u].append(v)
            adj[v].append(u)
            
        visited = [False] * V
        
        def dfs(curr, parent):
            visited[curr] = True
            for neighbor in adj[curr]:
                if not visited[neighbor]:
                    if dfs(neighbor, curr):
                        return True
                # Visited neighbor that isn't the direct parent means a cycle
                elif neighbor != parent:
                    return True
            return False
            
        # Check every component in case the graph is disconnected
        for i in range(V):
            if not visited[i]:
                if dfs(i, -1):
                    return True
                    
        return False

# --- Driver Code & Test Cases ---
if __name__ == "__main__":
    sol = Solution()

    # Test Case 1: Graph with a cycle (0 - 1 - 2 - 0)
    V1 = 4
    edges1 = [[0, 1], [0, 2], [1, 2], [2, 3]]
    print(f"Test Case 1 (Cycle present): {sol.isCycle(V1, edges1)}")

    # Test Case 2: Acyclic graph (Linear tree)
    V2 = 4
    edges2 = [[0, 1], [1, 2], [2, 3]]
    print(f"Test Case 2 (No cycle):      {sol.isCycle(V2, edges2)}")

    # Test Case 3: Disconnected graph where second component has a cycle (2 - 3 - 4 - 2)
    V3 = 5
    edges3 = [[0, 1], [2, 3], [3, 4], [4, 2]]
    print(f"Test Case 3 (Disconnected):  {sol.isCycle(V3, edges3)}")
