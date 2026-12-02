# This is a greedy approach. Complexity now is O(n2) but later we will see that it can be reduced down using minheap.

def dijkstra(adlist, v):
    visited = {i:False for i in adlist}
    distance = {i:float("inf") for i in adlist}
    distance[v] = 0

    for i in ad_list:
        min_dis = min([distance[i] for i in adlist if not visited[i]])
        v = [i for i in adlist if not visited[i] and distance[i] == min_dis][0]
        visited[v] = True
        for i in adlist[v]:
            if not visited[i]:
                distance[i] = min(adlist[v][i]+distance[v],distance[i])
    return distance
ad_list = {
    'A': {'B': 2, 'D': 10},
    'B': {'C': 3, 'D': 8},
    'C': {'D': 1},
    'D': {}
}
print(dijkstra(ad_list, 'A'))

# Heap Version
import heapq
def dijkstra(adlist, start):
    if not adlist:
        return {}

    distance = {node: float("inf") for node in adlist}
    distance[start] = 0
    pq = [(0, start)]

    while pq:
        curr_dist, curr = heapq.heappop(pq)
        if curr_dist > distance[curr]:
            continue

        for neighbor, weight in adlist[curr].items():
            new_dist = curr_dist + weight
            if new_dist < distance[neighbor]:
                distance[neighbor] = new_dist
                heapq.heappush(pq, (new_dist, neighbor))

    return distance
