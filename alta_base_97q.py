import heapq


def dijkstra(V, edges, src):
    # Build adjacency list: u -> [(v, weight), ...]
    adj = [[] for _ in range(V)]
    for u, v, w in edges:
        adj[u].append((v, w))
        adj[v].append((u, w))  # Remove this line if the graph is directed

    # Initialize distances with infinity, except the source node
    dist = [float('inf')] * V
    dist[src] = 0

    # Min-heap storing tuples of (current_distance, node)
    pq = [(0, src)]

    while pq:
        d, u = heapq.heappop(pq)

        # Skip if we already found a shorter path to u
        if d > dist[u]:
            continue

        for v, weight in adj[u]:
            if dist[u] + weight < dist[v]:
                dist[v] = dist[u] + weight
                heapq.heappush(pq, (dist[v], v))

    return dist


# Example Usage
if __name__ == '__main__':
    V = 5  # Number of vertices (0 to 4)
    # Edges represented as (u, v, weight)
    edges = [
        (0, 1, 2),
        (0, 2, 4),
        (1, 2, 1),
        (1, 3, 7),
        (2, 4, 3),
        (3, 4, 1),
    ]
    source = 0

    shortest_distances = dijkstra(V, edges, source)
    print(f'Shortest distances from node {source}: {shortest_distances}')
