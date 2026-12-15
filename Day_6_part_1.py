from collections import deque

with open("Day_6_input.txt") as f:
    instructions = f.read().splitlines()
    
#print(instructions)

# PART 1

connections = {}
for rule in instructions:
    parent, children = rule.split("-")
    parent = int(parent)
    if parent not in connections:
        connections[parent] = set()
    for child in children.split(","):
        connections[parent].update({int(child)})

connections_ref = connections.copy()
for parent, children in connections_ref.items():
    for child in children:
        child = int(child)
        if child not in connections:
            connections[child] = set()
        connections[child].update({int(parent)})

#print(connections)

corners = {node for node, neighbours in connections.items() if len(neighbours) == 2}
print(corners)

def min_bfs_distance(corner, connections_map):
    distance_map = {node: -1 for node in connections_map}
    distance_map[corner] = 0
    queue = deque([corner])
    while queue:
        node = queue.popleft()
        for neighbour in connections_map[node]:
            if distance_map[neighbour] == -1:
                distance_map[neighbour] = distance_map[node] + 1
                queue.append(neighbour)
    return distance_map

def find_center(connections_map):
    min_distance = float('inf')
    min_node = None
    for node in connections_map:
        distances = min_bfs_distance(node, connections_map)
        max_distance = max(distances.values())
        if max_distance < min_distance:
            min_distance = max_distance
            min_node = node
    return min_node

center = find_center(connections)
print(center)
