from itertools import combinations

with open("Day_3_input.txt") as f:
    values = f.readlines()

forest = [line.strip() for line in values]
print(forest[:5])

# PART 1
tree_positions = set()
for y, row in enumerate(forest):
    for x, cell in enumerate(row):
        if cell == "#":
            tree_positions.add((x, y))

print(f"Total trees: {len(tree_positions)}")

tree_row_pairs = []
for row in forest:
    row_pairs = list(combinations([x for x, cell in enumerate(row) if cell == "#"], 2))
    tree_row_pairs.extend([(forest.index(row), pair) for pair in row_pairs])
    print(f"Potential squares from this row: {len(row_pairs)}, given by {row_pairs}")

dist_list = []
for pair in tree_row_pairs:
    (y, (x1, x2)) = pair
    side_dist = x2 - x1
    dist_list.append(side_dist)

num_squares = 0
for pair, side_dist in zip(tree_row_pairs, dist_list):
    print(f"Tree pair: {pair}, horizontal distance: {side_dist}")
    if side_dist == 0:
        print(f"Skipping tree pair {pair} with zero horizontal distance")
        continue
    print(f"Processing tree pair {pair} with horizontal distance {side_dist}")
    x1, x2 = pair[1]
    y = pair[0]
    row = forest[y]
    for y2, row2 in enumerate(forest):
        for x3, cell in enumerate(row2):
            if cell == "#" and (x3 == x1 or x3 == x2) and (y2 - y) == side_dist:
                print(f"Found another tree at ({x3}, {y2}) for pair {pair} with matching horizontal distance {side_dist}")
                for x4, cell in enumerate(row2):
                    if cell == "#" and (x4 == x1 or x4 == x2) and (y2 - y) == side_dist and (y2, (x3, x4)) in tree_row_pairs:
                        print(f"Found another tree at ({x4}, {y2}) for pair {pair} with matching horizontal distance {side_dist}")
                        print(f"CONFIRMED SQUARE: ({x1}, {y}), ({x2}, {y}), ({x3}, {y2}), ({x4}, {y2}), side distance {side_dist}")
                        num_squares += 1
    
print(f"Total complete squares found: {num_squares}")


# PART 2
tree_pairs_p2 = list(combinations(tree_positions, 2))
num_squares_p2 = 0
for tree1, tree2 in tree_pairs_p2:
    x1, y1 = tree1
    x2, y2 = tree2
    dx = x2 - x1
    dy = y2 - y1
    if dx == 0 and dy == 0:
        continue
    tree3a = (x1 - dy, y1 + dx)
    tree3b = (x2 - dy, y2 + dx)
    tree4a = (x1 + dy, y1 - dx)
    tree4b = (x2 + dy, y2 - dx)
    
    if tree3a in tree_positions and tree3b in tree_positions:
        print(f"Found square with top-left corner at ({x1}, {y1}) and side distance {dx}")
        print(f"Square coordinates: ({x1}, {y1}), ({x2}, {y2}), ({tree3a[0]}, {tree3a[1]}), ({tree4a[0]}, {tree4a[1]})")
        num_squares_p2 += 1
    if tree4a in tree_positions and tree4b in tree_positions:
        print(f"Found square with top-left corner at ({x2}, {y2}) and side distance {dx}")
        print(f"Square coordinates: ({x1}, {y1}), ({x2}, {y2}), ({tree3b[0]}, {tree3b[1]}), ({tree4b[0]}, {tree4b[1]})")
        num_squares_p2 += 1

num_squares_p2 //= 4
print(f"Total complete squares found (Part 2): {num_squares_p2}")