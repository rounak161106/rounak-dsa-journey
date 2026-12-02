# 207. Course Schedule
# There are a total of numCourses courses you have to take, labeled from 0 to numCourses - 1. You are given an array prerequisites where prerequisites[i] = [ai, bi] indicates that you must take course bi first if you want to take course ai.

# For example, the pair [0, 1], indicates that to take course 0 you have to first take course 1.
# Return true if you can finish all courses. Otherwise, return false.



# Example 1:

# Input: numCourses = 2, prerequisites = [[1,0]]
# Output: true
# Explanation: There are a total of 2 courses to take.
# To take course 1 you should have finished course 0. So it is possible.
# Example 2:

# Input: numCourses = 2, prerequisites = [[1,0],[0,1]]
# Output: false
# Explanation: There are a total of 2 courses to take.
# To take course 1 you should have finished course 0, and to take course 0 you should also have finished course 1. So it is impossible.

def canFinish(numCourses: int, prerequisites: list[list[int]]):
    from collections import deque
    adlist = {i:[] for i in range(numCourses)}
    indegree = {i:0 for i in range(numCourses)}
    for i,j in prerequisites:
        adlist[j].append(i)
        indegree[i] += 1

    queue = deque()
    for i in indegree:
        if indegree[i] == 0:
            queue.append(i)
    taken = 0
    while queue:
        taken += 1
        curr_vertex = queue.popleft()
        for v in adlist[curr_vertex]:
            indegree[v] = indegree[v] - 1
            if indegree[v] == 0:
                queue.append(v)
    return taken == numCourses

print(canFinish())
