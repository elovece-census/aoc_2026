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

# PART 2

ref_corner = list(corners)[0]

distance_map_from_ref = min_bfs_distance(ref_corner, connections)
# Find the opposite corner from the reference corner by finding the node with the maximum distance from it
opposite_corner = max(distance_map_from_ref, key=lambda node: distance_map_from_ref[node])
distance_map_from_opposite = min_bfs_distance(opposite_corner, connections)

shortest_path_length_from_ref = float('inf')
for node in connections:
    if distance_map_from_ref[node] != -1 and distance_map_from_opposite[node] != -1:
        path_length = distance_map_from_ref[node] + distance_map_from_opposite[node]
        if path_length < shortest_path_length_from_ref:
            shortest_path_length_from_ref = path_length

print(shortest_path_length_from_ref)
print(opposite_corner)

adj_corner_to_ref = next(corner for corner in corners if corner != ref_corner)
distance_map_from_adj = min_bfs_distance(adj_corner_to_ref, connections)

A = (0, 0)
B = (shortest_path_length_from_ref, 0)

shortest_path_length_from_adj = float('inf')
for node in connections:
    if distance_map_from_adj[node] != -1 and distance_map_from_opposite[node] != -1:
        path_length = distance_map_from_adj[node] + distance_map_from_opposite[node]
        if path_length < shortest_path_length_from_adj:
            shortest_path_length_from_adj = path_length

print(shortest_path_length_from_adj)

for light in connections:
    dA = distance_map_from_ref[light]
    dB = distance_map_from_adj[light]
    if dA != -1 and dB != -1:
        x = (dA - dB + shortest_path_length_from_adj) / 2
        y = dA - x
        #print(f"Light {light} has temp coordinates ({x}, {y})")