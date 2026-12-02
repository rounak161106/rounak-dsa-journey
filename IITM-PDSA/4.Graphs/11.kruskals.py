# O(n2)
def kruskals(edges, vertices):
    edges.sort()
    tree_edges = []
    component = {i:i for i in vertices}
    for _,u,v in edges:
        if component[u] != component[v]:
            tree_edges.append((u,v))
            x = component[u]
            for i in vertices:
                if component[i] == x:
                    component[i] = component[v]
    return tree_edges


vertices = ['A', 'B', 'C', 'D', 'E', 'F']
edges = [
    (2, 'A', 'B'),
    (6, 'A', 'D'),
    (3, 'B', 'C'),
    (8, 'B', 'D'),
    (8, 'B', 'E'),
    (5, 'C', 'E'),
    (7, 'C', 'F'),
    (9, 'D', 'E'),
    (4, 'E', 'F'),
    (1, 'C', 'F'),  # Let's make C-F weight 1 so there's a super-light edge to test cycle skipping
]
print(kruskals(edges, vertices))