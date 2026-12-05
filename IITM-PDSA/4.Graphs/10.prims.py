# O(n2)
def nbr(adlist):
    visited = {i:False for i in adlist}
    nbr = {i:-1 for i in adlist}
    distance = {i:float("inf") for i in adlist}
    distance['A'] = 0

    for i in adlist:
        mini_dist = min([distance[i] for i in adlist if not visited[i]])
        vertex = [i for i in adlist if not visited[i] and distance[i]==mini_dist][0]

        visited[vertex] = True
        for k,w in adlist[vertex].items():
            if not visited[k]:
                if w < distance[k]:
                    distance[k] = w
                    nbr[k] = vertex
    return nbr


mst_graph = {
    'A': {'B': 2, 'D': 6},
    'B': {'A': 2, 'C': 3, 'D': 8, 'E': 8},
    'C': {'B': 3, 'E': 5, 'F': 7},
    'D': {'A': 6, 'B': 8, 'E': 9},
    'E': {'B': 8, 'C': 5, 'D': 9, 'F': 4},
    'F': {'C': 7, 'E': 4}
}
<<<<<<< Updated upstream
print(nbr(mst_graph))

## Heap version
import heapq

def prim(adlist, start):
    if not adlist:
        return 0  # Or return {} if returning parent/edge mappings

    # Tracks the minimum edge weight needed to connect each node to the MST
    min_weight = {node: float("inf") for node in adlist}
    min_weight[start] = 0

    visited = set()
    pq = [(0, start)]
    total_cost = 0

    while pq:
        curr_weight, curr = heapq.heappop(pq)

        # Skip if already added to the MST
        if curr in visited:
            continue

        visited.add(curr)
        total_cost += curr_weight

        for neighbor, weight in adlist[curr].items():
            # Only consider unvisited nodes with a cheaper connecting edge
            if neighbor not in visited and weight < min_weight[neighbor]:
                min_weight[neighbor] = weight
                heapq.heappush(pq, (weight, neighbor))

    return total_cost

# Example Usage (using your nested dictionary format)
graph = {
    'A': {'B': 4, 'C': 2},
    'B': {'A': 4, 'C': 1, 'D': 5},
    'C': {'A': 2, 'B': 1, 'D': 8, 'E': 10},
    'D': {'B': 5, 'C': 8, 'E': 2},
    'E': {'C': 10, 'D': 2}
}

print(prim(graph, 'A'))  # Output: 10
=======
print(nbr(mst_graph))
>>>>>>> Stashed changes
