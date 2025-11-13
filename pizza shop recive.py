import heapq

def dijkstra(graph, start):
    shortest_time = {node: float('inf') for node in graph}
    shortest_time[start] = 0
    pq = [(0, start)]  

    while pq:
        current_time, node = heapq.heappop(pq)

        for neighbor, time in graph[node].items():
            new_time = current_time + time
            if new_time < shortest_time[neighbor]:
                shortest_time[neighbor] = new_time
                heapq.heappush(pq, (new_time, neighbor))
    
    return shortest_time

graph = {
    'Shop': {'A': 10, 'B': 15},
    'A': {'Shop': 10, 'C': 12, 'D': 15},
    'B': {'Shop': 15, 'D': 10},
    'C': {'A': 12, 'D': 2, 'E': 5},
    'D': {'A': 15, 'B': 10, 'C': 2, 'E': 1},
    'E': {'C': 5, 'D': 1}
}

start = 'Shop'
result = dijkstra(graph, start)

print("Minimum Time (in minutes) from Pizza Shop to each location:")
for location, time in result.items():
    print(f"{location}: {time}")
