#Complexity is O(mn)
# as we know that a path has at most n-1 edges, so if we relax the graph n-1 times, then we will get the shortest path from source.
def bellman_ford(adlist, source):
    distance = {i:float("inf") for i in adlist}
    n = len(adlist)
    distance[source] = 0
    for i in range(n-1):
        for u in adlist:
            for v in adlist[u]:
                distance[v] = min(distance[v], distance[u]+adlist[u][v])
    return distance

weighted_digraph = {
    'A': {'B': 4, 'D': 5},
    'B': {'C': 2},
    'C': {'D': -5},
    'D': {'E': 1},
    'E': {}
}
print(bellman_ford(weighted_digraph, 'A'))