# 1091. Shortest Path in Binary Matrix
# Given an n x n binary matrix grid, return the length of the shortest clear path in the matrix. If there is no clear path, return -1.
# A clear path in a binary matrix is a path from the top-left cell (i.e., (0, 0)) to the bottom-right cell (i.e., (n - 1, n - 1)) such that:
# All the visited cells of the path are 0.
# All the adjacent cells of the path are 8-directionally connected (i.e., they are different and they share an edge or a corner).
# The length of a clear path is the number of visited cells of this path.
# Example 1:
# Input: grid = [[0,1],[1,0]]
# Output: 2
def shortestPathBinaryMatrix(grid: list[list[int]]) -> int:
    n = len(grid)
    if grid[0][0] == 1 or grid[n-1][n-1] == 1:
        return -1
    from collections import deque
    queue = deque()

    def mark_visited(x,y):
        for dx,dy in [(1,0), (-1,0), (0,1), (0,-1), (1,1), (1,-1), (-1,1), (-1,-1)]:
            nx,ny = x+dx, y+dy
            if 0 <= nx < n and 0 <= ny < n and grid[nx][ny] == 0:
                queue.append((nx,ny))
                grid[nx][ny] = 1

    queue.append((0,0))
    grid[0][0] = 1
    count = 0
    while queue:
        count += 1
        size = len(queue)
        for _ in range(size):
            x,y = queue.popleft()
            if x == n - 1 and y == n - 1:
                return count
            mark_visited(x,y)

    return -1

print(shortestPathBinaryMatrix([[0,0,0],[1,1,0],[1,1,0]]))
