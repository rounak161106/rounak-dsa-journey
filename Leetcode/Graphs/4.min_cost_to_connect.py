# 1584. Min Cost to Connect All Points
# You are given an array points representing integer coordinates of some points on a 2D-plane, where points[i] = [xi, yi].
# The cost of connecting two points [xi, yi] and [xj, yj] is the manhattan distance between them: |xi - xj| + |yi - yj|, where |val| denotes the absolute value of val.
# Return the minimum cost to make all points connected. All points are connected if there is exactly one simple path between any two points.
# Example 1:
# Input: points = [[0,0],[2,2],[3,10],[5,2],[7,0]]
# Output: 20
# We can connect the points as shown above to get the minimum cost of 20.
# Notice that there is a unique path between every pair of points.
# Example 2:
# Input: points = [[3,12],[-2,5],[-4,1]]
# Output: 18
def minCostConnectPoints(points: list[list[int]]) -> int:
    import heapq
    visited = {(i,j): False for i,j in points}
    distance = {(i,j): float("inf") for i,j in points}
    distance[(points[0][0], points[0][1])] = 0
    heap = [(0,(points[0][0], points[0][1]))]
    res = 0
    while heap:
        curr_dis, vertex = heapq.heappop(heap)
        if visited[vertex]:
            continue
        visited[vertex] = True
        res += curr_dis

        mini = float("inf")
        for i,j in points:
            diff = abs(i-vertex[0]) + abs(j-vertex[1])
            if not visited[(i, j)] and diff < distance[(i, j)]:
                distance[(i, j)] = diff
                heapq.heappush(heap, (diff, (i, j)))

    return res
print(minCostConnectPoints([[3,12],[-2,5],[-4,1]]))
