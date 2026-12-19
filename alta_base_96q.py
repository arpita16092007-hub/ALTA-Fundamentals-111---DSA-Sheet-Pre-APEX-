from collections import deque

def topo_sort_kahn(V, adj):
    in_degree = [0] * V
    
    # Calculate in-degree for every vertex
    for u in range(V):
        for v in adj[u]:
            in_degree[v] += 1
            
    # Enqueue all vertices with in-degree 0
    queue = deque([i for i in range(V) if in_degree[i] == 0])
    topo_order = []
    
    while queue:
        u = queue.popleft()
        topo_order.append(u)
        
        # Decrease in-degree of adjacent nodes
        for v in adj[u]:
            in_degree[v] -= 1
            if in_degree[v] == 0:
                queue.append(v)
                
    return topo_order
