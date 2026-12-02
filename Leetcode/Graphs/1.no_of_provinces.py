# 547. Number of Provinces
# There are n cities. Some of them are connected, while some are not. If city a is connected directly with city b, and city b is connected directly with city c, then city a is connected indirectly with city c.
# A province is a group of directly or indirectly connected cities and no other cities outside of the group.
# You are given an n x n matrix isConnected where isConnected[i][j] = 1 if the ith city and the jth city are directly connected, and isConnected[i][j] = 0 otherwise.
# Return the total number of provinces.
# Input: isConnected = [[1,1,0],[1,1,0],[0,0,1]]
# Output: 2
# Input: isConnected = [[1,0,0],[0,1,0],[0,0,1]]
# Output: 3

def findCircleNum(isConnected):
    size = len(isConnected)
    # def neighbours(i):
    #     nbrs = []
    #     for j in range(size):
    #         if isConnected[i][j] == 1:
    #             nbrs.append(j)
    #     return nbrs

    visited = {i:False for i in range(size)}
    def dfs(vertex):
        visited[vertex] = True
        # for v in neighbours(vertex):
        for v in range(size):         # slight optimization
            if isConnected[vertex][v] and not visited[v]:
                dfs(v)
        
    ctr = 0
    for i in range(size):
        if not visited[i]:
            dfs(i)
            ctr += 1
    return ctr

print(findCircleNum([[1,1,0],[1,1,0],[0,0,1]]))