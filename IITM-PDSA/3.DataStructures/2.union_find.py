## Data Structure to maintain collection of disjoint sets.
## Supports three operations :
## - makeUnionFind(S) : set up initial singleton components {s} for each s in S
## - find(s) : return the component containing s
## - union(s,s`) : merge compopnents containing s, s`
# We also have members[c] which tells which vertices belong to this particular component no. c and also size[c] which says how many members we have in component c, in short the length of members[c]

class MakeUnionFind:
    def __init__(self):
        self.components = {}
        self.members = {}
        self.size = {}
    def make_union_find(self,vertices):
        for vertex in range(vertices):
            self.components[vertex] = vertex
            self.members[vertex] = [vertex]
            self.size[vertex] = 1
    def find(self,vertex):
        return self.components[vertex]
    def union(self,u,v):
        c_old = self.components[u]
        c_new = self.components[v]
        # Always add member in components which have greater size
        if self.size[c_new] >= self.size[c_old]:
            for x in self.members[c_old]:
                self.components[x] = c_new
                self.members[c_new].append(x)
                self.size[c_new] += 1
        else:
            for x in self.members[c_new]:
                self.components[x] = c_old
                self.members[c_old].append(x)
                self.size[c_old] += 1
# Complexity analysis
# MakeUnionFind(S) — O(n)
# Find(i) — O(1)
# Union(i,j) — O(log n)

