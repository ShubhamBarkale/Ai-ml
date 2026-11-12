# Q36. Implement Topological Sorting for a Directed Acyclic Graph
graph = {
    0: [1, 2],
    1: [3],
    2: [3],
    3: [],
}

incoming_edges = {node: 0 for node in graph}

for node in graph:
    for neighbor in graph[node]:
        incoming_edges[neighbor] += 1

ready_nodes = []
for node in graph:
    if incoming_edges[node] == 0:
        ready_nodes.append(node)

topological_order = []

while ready_nodes:
    node = ready_nodes.pop(0)
    topological_order.append(node)

    for neighbor in graph[node]:
        incoming_edges[neighbor] -= 1
        if incoming_edges[neighbor] == 0:
            ready_nodes.append(neighbor)

if len(topological_order) != len(graph):
    print("The graph contains a cycle; topological sorting is not possible")
else:
    print("Topological order:", topological_order)
