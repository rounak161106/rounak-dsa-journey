# 994. Rotting Oranges
# You are given an m x n grid where each cell can have one of three values:

# 0 representing an empty cell,
# 1 representing a fresh orange, or
# 2 representing a rotten orange.
# Every minute, any fresh orange that is 4-directionally adjacent to a rotten orange becomes rotten.

# Return the minimum number of minutes that must elapse until no cell has a fresh orange. If this is impossible, return -1.
# Example 1:
# Input: grid = [[2,1,1],[1,1,0],[0,1,1]]
# Output: 4

# Example 2:
# Input: grid = [[2,1,1],[0,1,1],[1,0,1]]
# Output: -1
# Explanation: The orange in the bottom left corner (row 2, column 0) is never rotten, because rotting only happens 4-directionally.

# Example 3:
# Input: grid = [[0,2]]
# Output: 0
# Explanation: Since there are already no fresh oranges at minute 0, the answer is just 0.

def orangesRotting(grid):
    from collections import deque
    queue = deque()
    m,n = len(grid), len(grid[0])
    count = 0

    def mark_rotten(x,y):
        for dx,dy in [(-1,0), (1,0), (0,1), (0,-1)]:
            nx, ny = x+dx, y+dy
            if 0 <= nx < m and 0 <= ny < n and grid[nx][ny] == 1:
                flag = True
                queue.append((nx,ny))
                grid[nx][ny] = 2

    for i in range(m):
        for j in range(n):
            if grid[i][j] == 2:
                queue.append((i,j))

    while queue:
        size = len(queue)
        for _ in range(size):
            i,j = queue.popleft()
            mark_rotten(i,j)
        if queue:
            count += 1

    for i in range(m):
        for j in range(n):
            if grid[i][j] == 1:
                return -1
    return count

print(orangesRotting([[2,1,1],[0,1,1],[1,0,1]]))
