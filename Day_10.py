from collections import deque
import heapq

with open("Day_10_input.txt") as f:
    mazes = f.read().splitlines()
    mazes = [maze.splitlines() for maze in "\n".join(mazes).split("\n\n")]
    
print(mazes)

# PART 1

traversible_dict: dict[int, set[tuple[int, int]]] = {}
starting_coords_dict: dict[int, set[tuple[int, int]]] = {}
shelter_dict: dict[int, set[tuple[int, int]]] = {}

i = 0
for maze in mazes:
    traversible: set[tuple[int, int]] = set()
    starting_coords: set[tuple[int, int]] = set()
    shelters: set[tuple[int, int]] = set()
    maze_index = i
    for y, row in enumerate(maze):
        for x, cell in enumerate(row):
            if cell != "#":
                traversible.add((x, y))
            if cell == "@":
                starting_coords.add((x, y))
            if cell == "S":
                shelters.add((x, y))
    traversible_dict[maze_index] = traversible
    starting_coords_dict[maze_index] = starting_coords
    shelter_dict[maze_index] = shelters
    i += 1

    
def get_traversible_neighbors(
    position: tuple[int, int],
    maze_index: int
) -> list[tuple[int, int]]:
    x, y = position
    neighbors = [(x+1, y), (x-1, y), (x, y+1), (x, y-1)]
    return [
        neighbor
        for neighbor in neighbors
        if neighbor in traversible_dict[maze_index]
    ]


# Identify connected components of traversible cells in a maze (not blocked by walls)
def identify_components(maze_index: int) -> list[set[tuple[int, int]]]:
    visited: set[tuple[int, int]] = set()
    components: list[set[tuple[int, int]]] = []
    for position in traversible_dict[maze_index]:
        if position not in visited:
            component: set[tuple[int, int]] = set()
            stack = [position]
            while stack:
                current = stack.pop()
                if current not in visited:
                    visited.add(current)
                    component.add(current)
                    stack.extend(get_traversible_neighbors(current, maze_index))
            components.append(component)
    return components


def single_robot(maze_index: int, robot_position: tuple[int, int]) -> int:
    queue = deque([(robot_position, 0)])
    visited = {robot_position}
    while queue:
        position, steps = queue.popleft()
        if position in shelter_dict[maze_index]:
            return steps
        for neighbor in get_traversible_neighbors(position, maze_index):
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append((neighbor, steps + 1))
    return -1


def multi_robot(
    maze_index: int,
    component: set[tuple[int, int]],
    shelter: set[tuple[int, int]],
    robot_positions: set[tuple[int, int]]
) -> int:
    initial_positions = frozenset(robot_positions & component)
    queue = deque([(initial_positions, 0)])
    visited = {initial_positions}
    while queue:
        positions, steps = queue.popleft()
        if all(pos in shelter for pos in positions):
            return steps
        for pos in positions:
            for next_pos in get_traversible_neighbors(pos, maze_index):
                if next_pos not in positions and next_pos in component:
                    next_robot_positions = (positions - {pos}) | {next_pos}
                    if frozenset(next_robot_positions) not in visited:
                        visited.add(frozenset(next_robot_positions))
                        queue.append((frozenset(next_robot_positions), steps + 1))
    print(f"No solution found for maze {maze_index}")
    return -1


def solve_region(maze_index: int, robot_positions: set[tuple[int, int]]) -> int:
    region_components = [
        component
        for component in identify_components(maze_index)
        if component & robot_positions
    ]
    total_steps = 0
    for component in region_components:
        robots_in_component = robot_positions & component
        shelters_in_component = shelter_dict[maze_index] & component
        if len(robots_in_component) == 1:
            steps = single_robot(maze_index, next(iter(robots_in_component)))
            if steps == -1:
                return -1
        else:
            steps = multi_robot(maze_index, component, shelters_in_component, robots_in_component)
            if steps == -1:
                return -1
        total_steps += steps
        print(f"Component {component} solved in {steps} steps")
    return total_steps


final_product = 1
for maze_index in range(len(mazes)):
    result = solve_region(maze_index, starting_coords_dict[maze_index])
    if result == -1:
        print(f"Failed to solve maze {maze_index}")
        break
    final_product *= result
    print(f"Maze {maze_index}: {result}")
print(f"Final product: {final_product}")

# PART 2

directions = [(0, 1), (1, 0), (0, -1), (-1, 0)]
# Apply a movement instruction to all robots in the maze simultaneously
def apply_instruction(
    maze_index: int,
    robot_positions: set[tuple[int, int]],
    direction: tuple[int, int]
) -> set[tuple[int, int]]:
    new_positions = set()
    next_cell = lambda r: (r[0] + direction[0], r[1] + direction[1])
    #move_order = sorted(robot_positions, key=next_cell)
    for dir in directions:
        move_order = sorted(robot_positions, key=lambda r: (r[0] + dir[0], r[1] + dir[1]))
        if dir == (0, 1):
            front = min(r[0] for r in move_order)
            
        if dir == (0, -1):
            front = max(r[0] for r in move_order)
        if dir == (1, 0):
            front = min(r[1] for r in move_order)
        if dir == (-1, 0):
            front = max(r[1] for r in move_order)
    return new_positions


def bfs(start: tuple[int, int], goal: tuple[int, int], traversible: set[tuple[int, int]]) -> float:
    queue = deque([(start, 0)])
    visited = {start}
    while queue:
        (x, y), distance = queue.popleft()
        if (x, y) == goal:
            return distance
        for neighbor in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
            if neighbor in traversible and neighbor not in visited:
                visited.add(neighbor)
                queue.append((neighbor, distance + 1))
    return float('inf')


# Distance heuristic
def heuristic(maze_index: int, robot_positions: set[tuple[int, int]], shelters_in_region: set[tuple[int, int]]) -> float:
    # Heuristic: max of shortest path distances from each robot to the nearest shelter
    max_distance = 0
    for robot in robot_positions:
        nearest_shelter_distance: float | None = None
        for shelter in shelters_in_region:
            bfs_distance = bfs(robot, shelter, traversible_dict[maze_index])
            if nearest_shelter_distance is None or bfs_distance < nearest_shelter_distance:
                nearest_shelter_distance = bfs_distance
        if nearest_shelter_distance is not None:
            max_distance = max(max_distance, nearest_shelter_distance)
    return max_distance


# Multi-robot solver using A* search with a heuristic
def multi_robot_p2(
    maze_index: int,
    shelters_in_region: set[tuple[int, int]],
    robot_position: set[tuple[int, int]]
) -> int:
    robot_order = sorted(robot_position, key=lambda r: (r[0], r[1]))
    # Priority queue for A* search
    open_set = []
    came_from = {}
    heapq.heappush(open_set, (heuristic(maze_index, set(robot_order), shelters_in_region), tuple(robot_order)))
    # Cost from start to the current state
    g_score = {tuple(robot_order): 0}
    while open_set:
        _, current_state = heapq.heappop(open_set)
        if set(current_state) <= shelters_in_region:
            return g_score[current_state]
        # Check valid 4-directional moves for each robot
        for dr, dc in directions:
            # Apply the move to each robot and generate the new state
            next_state = apply_instruction(maze_index, current_state, (dr, dc))
            # Ensure neighboring positions are traversible (no robot moves into a wall)
            if any(pos not in traversible_dict[maze_index] for pos in next_state):
                continue
            tentative_g = g_score[current_state] + 1
            if tentative_g < g_score.get(tuple(sorted(next_state, key=lambda r: (r[0], r[1]))), float('inf')):
                new_state = tuple(sorted(next_state, key=lambda r: (r[0], r[1])))
                came_from[new_state] = current_state
                g_score[new_state] = tentative_g
                heapq.heappush(open_set, (tentative_g + heuristic(maze_index, set(new_state), shelters_in_region), new_state))
    return -1


# Solve a single region for part 2 using the multi-robot solver
def solve_region_p2(maze_index: int, robot_positions: set[tuple[int, int]]) -> int:
    shelters_in_region = shelter_dict[maze_index]
    current_robot_positions = set(robot_positions)
    steps = multi_robot_p2(maze_index, shelters_in_region, current_robot_positions)
    if steps == -1:
        return -1
    return steps


final_product = 1
for maze_index in range(len(mazes)):
    result = solve_region_p2(maze_index, starting_coords_dict[maze_index])
    if result == -1:
        print(f"Failed to solve maze {maze_index}")
        break
    final_product *= result
    print(f"Maze {maze_index}: {result}")
print(f"Final product: {final_product}")
