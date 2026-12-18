class Solution:
    def isCyclic(self, V: int, adj: list[list[int]]) -> bool:
        visited = [False] * V
        rec_stack = [False] * V

        def dfs(node: int) -> bool:
            visited[node] = True
            rec_stack[node] = True

            for neighbor in adj[node]:
                # If not visited, recurse on the neighbor
                if not visited[neighbor]:
                    if dfs(neighbor):
                        return True
                # If already in the current recursion stack, a cycle exists
                elif rec_stack[neighbor]:
                    return True

            # Remove the node from the recursion stack before backtracking
            rec_stack[node] = False
            return False

        # Check all components in case the graph is disconnected
        for i in range(V):
            if not visited[i]:
                if dfs(i):
                    return True

        return False

# --- Example Usage & Output ---
if __name__ == "__main__":
    sol = Solution()

    # Example 1: Graph with a cycle (0 -> 1 -> 2 -> 0)
    V1 = 4
    adj1 = [[1], [2], [0, 3], []]
    print(f"Graph 1 contains cycle: {sol.isCyclic(V1, adj1)}")

    # Example 2: Directed Acyclic Graph (DAG) (0 -> 1 -> 2, 0 -> 2)
    V2 = 3
    adj2 = [[1, 2], [2], []]
    print(f"Graph 2 contains cycle: {sol.isCyclic(V2, adj2)}")
