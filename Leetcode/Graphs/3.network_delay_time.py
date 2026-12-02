# 743. Network Delay Time
# You are given a network of n nodes, labeled from 1 to n. You are also given times, a list of travel times as directed edges times[i] = (ui, vi, wi), where ui is the source node, vi is the target node, and wi is the time it takes for a signal to travel from source to target.
# We will send a signal from a given node k. Return the minimum time it takes for all the n nodes to receive the signal. If it is impossible for all the n nodes to receive the signal, return -1
# Example 1:
# Input: times = [[2,1,1],[2,3,1],[3,4,1]], n = 4, k = 2
# Output: 2

# Example 2:
# Input: times = [[1,2,1]], n = 2, k = 1
# Output: 1

# Example 3:
# Input: times = [[1,2,1]], n = 2, k = 2
# Output: -1
def networkDelayTime(times: list[list[int]], n: int, k: int) -> int:
    import heapq
    adlist = {i:[] for i in range(1,n+1)}
    distance = {i: float("inf") for i in range(1,n+1)}
    for u,v,w in times:
        adlist[u].append((v,w))
    distance[k] = 0
    heap = [(0,k)]
    while heap:
        dis, v = heapq.heappop(heap)
        if dis > distance[v]:
            continue

        for neighbour, weight in adlist[v]:
            new_dist = weight + dis
            if new_dist < distance[neighbour]:
                distance[neighbour] = new_dist
                heapq.heappush(heap, (new_dist, neighbour))
    for i in adlist:
        if distance[i] == float("inf"):
            return -1
    return max(distance.values())
print(networkDelayTime([[2,1,1],[2,3,1],[3,4,1]], 4, 2))
