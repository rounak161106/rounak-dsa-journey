# 684. Redundant Connection
# In this problem, a tree is an undirected graph that is connected and has no cycles.
# You are given a graph that started as a tree with n nodes labeled from 1 to n, with one additional edge added. The added edge has two different vertices chosen from 1 to n, and was not an edge that already existed. The graph is represented as an array edges of length n where edges[i] = [ai, bi] indicates that there is an edge between nodes ai and bi in the graph.
# Return an edge that can be removed so that the resulting graph is a tree of n nodes. If there are multiple answers, return the answer that occurs last in the input.
# Example 1:
# Input: edges = [[1,2],[1,3],[2,3]]
# Output: [2,3]
def findRedundantConnection(edges: list[list[int]]) -> list[int]:
    n = len(edges)
    component = [i for i in range(n+1)]
    members = {i:[i] for i in range(n+1)}
    size = {i:1 for i in range(n+1)}
    def find(u):
        return component[u]
    def union(u,v):
        comp_u = find(u)
        comp_v = find(v)
        if size[comp_u] <= size[comp_v]:
            for i in members[comp_u]:
                component[i] = comp_v
                members[comp_v].append(i)
                size[comp_v]+=1
        else:
            for i in members[comp_v]:
                component[i] = comp_u
                members[comp_u].append(i)
                size[comp_u]+=1
    for u,v in edges:
        if find(u) == find(v):
            return [u,v]
        union(u,v)

print(findRedundantConnection([[1,2],[1,3],[2,3]]))
