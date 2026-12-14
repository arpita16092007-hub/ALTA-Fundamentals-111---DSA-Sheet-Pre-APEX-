def build_and_print_graph(n, edges):
    # 1. Adjacency List (1-indexed)
    adj_list = {i: [] for i in range(1, n + 1)}
    # 2. Adjacency Matrix (n x n, 0-indexed internally for 1..n vertices)
    adj_matrix = [[0] * n for _ in range(n)]
    for u, v in edges:
        # Add to Adjacency List (Undirected)
        adj_list[u].append(v)
        adj_list[v].append(u)       
        # Add to Adjacency Matrix (Undirected)
        adj_matrix[u - 1][v - 1] = 1
        adj_matrix[v - 1][u - 1] = 1
    # Print Adjacency List
    print("Adjacency List:")
    for vertex, neighbors in adj_list.items():
        print(f"{vertex} -> {neighbors}")
    # Print Adjacency Matrix
    print("\nAdjacency Matrix:")
    for row in adj_matrix:
        print(" ".join(map(str, row)))
# Example Usage
n = 4
edges = [[1, 2], [1, 3], [2, 3], [3, 4]]
build_and_print_graph(n, edges)
