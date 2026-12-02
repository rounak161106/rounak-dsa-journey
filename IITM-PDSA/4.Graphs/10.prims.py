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
print(nbr(mst_graph))