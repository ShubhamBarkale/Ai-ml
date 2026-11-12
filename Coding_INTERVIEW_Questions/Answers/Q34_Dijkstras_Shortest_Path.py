# Q34. Find Shortest Paths in a Weighted Graph Using Dijkstra's Algorithm
import heapq

graph = {
    "A": [("B", 4), ("C", 1)],
    "B": [("D", 1)],
    "C": [("B", 2), ("D", 5)],
    "D": [],
}
start_node = "A"

distances = {node: float("inf") for node in graph}
distances[start_node] = 0
nodes_to_visit = [(0, start_node)]

while nodes_to_visit:
    current_distance, current_node = heapq.heappop(nodes_to_visit)

    if current_distance > distances[current_node]:
        continue

    for neighbor, edge_weight in graph[current_node]:
        new_distance = current_distance + edge_weight
        if new_distance < distances[neighbor]:
            distances[neighbor] = new_distance
            heapq.heappush(nodes_to_visit, (new_distance, neighbor))

print("Shortest distances from", start_node, ":", distances)
