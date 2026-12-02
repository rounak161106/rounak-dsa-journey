def floyd_warshall(adlist):
    SP = [[float("inf") for j in graph] for i in graph]
    nodes = list(adlist.keys())
    idx = {node: i for i, node in enumerate(nodes)}
    for i in adlist:
        SP[idx[i]][idx[i]] = 0
    for u,neighbours in adlist.items():
        for v,weight in neighbours.items():
            SP[idx[u]][idx[v]] = weight
    n=len(adlist)
    for k in range(n):
        for u in range(n):
            for v in range(n):
                SP[u][v] = min(SP[u][k] + SP[k][v], SP[u][v])
    return SP
graph = {
    'A': {'B': 4, 'D': 5},
    'B': {'C': 2},
    'C': {'D': -5},
    'D': {'E': 1},
    'E': {}
}

print(floyd_warshall(graph))