# Q35. Detect a Cycle in a Directed and an Undirected Graph
directed_graph = {
    0: [1],
    1: [2],
    2: [0],
    3: [],
}

visit_state = {node: 0 for node in directed_graph}
directed_cycle_found = False

for start_node in directed_graph:
    if visit_state[start_node] != 0:
        continue

    stack = [(start_node, False)]

    while stack:
        node, returning = stack.pop()

        if returning:
            visit_state[node] = 2
            continue

        if visit_state[node] == 1:
            directed_cycle_found = True
            break
        if visit_state[node] == 2:
            continue

        visit_state[node] = 1
        stack.append((node, True))
        for neighbor in directed_graph[node]:
            if visit_state[neighbor] == 1:
                directed_cycle_found = True
                break
            if visit_state[neighbor] == 0:
                stack.append((neighbor, False))

        if directed_cycle_found:
            break

undirected_graph = {
    0: [1, 2],
    1: [0, 2],
    2: [0, 1, 3],
    3: [2],
}

visited_nodes = set()
undirected_cycle_found = False

for start_node in undirected_graph:
    if start_node in visited_nodes:
        continue

    stack = [(start_node, None)]
    visited_nodes.add(start_node)

    while stack:
        node, parent = stack.pop()

        for neighbor in undirected_graph[node]:
            if neighbor not in visited_nodes:
                visited_nodes.add(neighbor)
                stack.append((neighbor, node))
            elif neighbor != parent:
                undirected_cycle_found = True

print("Directed graph has a cycle:", directed_cycle_found)
print("Undirected graph has a cycle:", undirected_cycle_found)
