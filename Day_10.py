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

    print(f"Maze {maze_index}: {result}")
print(f"Final product: {final_product}")
