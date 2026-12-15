from pathlib import Path

board = Path("Day_9_input.txt").read_text().splitlines()
    
print(board)

parts_dict = {
    '|': (2, 'up', 'down'),
    '-': (3, 'left', 'right'),
    'F': (5, 'down', 'right'),
    '7': (7, 'down', 'left'),
    'L': (11, 'up', 'right'),
    'J': (13, 'up', 'left')
}
dir_dict = {'up': 'down', 'down': 'up', 'left': 'right', 'right': 'left'}


def is_valid_shape(r: int, c: int, shape: str) -> bool:
    for direction in dir_dict.keys():
        if direction in parts_dict[shape][1:]:
            shape_connects = True
        else:
            shape_connects = False
        dr, dc = 0, 0
        if direction == 'up':
            dr = -1
        elif direction == 'down':
            dr = 1
        elif direction == 'left':
            dc = -1
        elif direction == 'right':
            dc = 1
        nr, nc = r + dr, c + dc
        neighbor = board[nr][nc] if (0 <= nr < len(board) and 0 <= nc < len(board[nr])) else None
        if shape_connects and (neighbor is None or neighbor == '#'):
            return False
        elif neighbor == '.':
            continue
        elif neighbor in parts_dict:
            if dir_dict[direction] in parts_dict[neighbor][1:]:
                neighbor_connects = True
            else:
                neighbor_connects = False
            if shape_connects and not neighbor_connects:
                return False
            elif not shape_connects and neighbor_connects:
                return False
    return True


solved_tiles = []
board_changed = True
while board_changed:
    board_changed = False
    for r in range(len(board)):
        for c in range(len(board[r])):
            if board[r][c] == '.':
                valid_shapes = list(parts_dict.keys())
                for shape in parts_dict.keys():
                    if not is_valid_shape(r, c, shape):
                        valid_shapes.remove(shape)
                if not valid_shapes:
                    print(f"No valid shapes at ({r}, {c})")
                    raise ValueError(f"No valid shapes at ({r}, {c})")
                elif len(valid_shapes) == 1:
                    print(f"Possible shapes {valid_shapes} at ({r}, {c})")
                    solved_tiles.append((r, c, valid_shapes[0]))
                    board[r] = board[r][:c] + valid_shapes[0] + board[r][c+1:]
                    board_changed = True
                else:
                    continue
    if not board_changed:
        break

total_time = 0
for r in range(len(board)):
    for c in range(len(board[r])):
        if board[r][c] in parts_dict:
            position_factor = 1 + r + 1000 * c
            tile_time = parts_dict[board[r][c]][0] * position_factor
            total_time += tile_time
print(total_time)

# PART 2

def is_valid_shape_p2(board: list[str], r: int, c: int, shape: str) -> bool:
    for direction in dir_dict.keys():
        if direction in parts_dict[shape][1:]:
            shape_connects = True
        else:
            shape_connects = False
        dr, dc = 0, 0
        if direction == 'up':
            dr = -1
        elif direction == 'down':
            dr = 1
        elif direction == 'left':
            dc = -1
        elif direction == 'right':
            dc = 1
        nr, nc = r + dr, c + dc
        neighbor = board[nr][nc] if (0 <= nr < len(board) and 0 <= nc < len(board[nr])) else None
        if shape_connects and (neighbor is None or neighbor == '#'):
            return False
        elif neighbor == '.':
            continue
        elif neighbor in parts_dict:
            if dir_dict[direction] in parts_dict[neighbor][1:]:
                neighbor_connects = True
            else:
                neighbor_connects = False
            if shape_connects and not neighbor_connects:
                return False
            elif not shape_connects and neighbor_connects:
                return False
    return True


def deduce_shape(board: list[str], r: int, c: int) -> str | None:
    valid_shapes = list(parts_dict.keys())
    for shape in parts_dict.keys():
        if not is_valid_shape_p2(board, r, c, shape):
            valid_shapes.remove(shape)
    if len(valid_shapes) == 1:
        return valid_shapes[0]
    return None


def repair_board(board: list[str]) -> bool:
    board_changed = True
    while board_changed:
        board_changed = False
        for r in range(len(board)):
            for c in range(len(board[r])):
                if board[r][c] == '.':
                    deduced_shape = deduce_shape(board, r, c)
                    if deduced_shape is None:
                        return False
                    board[r] = board[r][:c] + deduced_shape + board[r][c+1:]
                    board_changed = True
        if not board_changed:
            break
    return True


def search(board: list[str]) -> list[str] | None:
    if not repair_board(board):
        return None
    remaining_broken = False
    for r in range(len(board)):
        for c in range(len(board[r])):
            if board[r][c] == '.':
                remaining_broken = True
                for shape in parts_dict.keys():
                    board_copy = [row[:] for row in board]
                    board_copy[r] = board_copy[r][:c] + shape + board_copy[r][c+1:]
                    result = search(board_copy)
                    if result:
                        return result
                return None
    if remaining_broken:
        return None 
    else:
        return board


def get_time(board: list[str]) -> int:
    total_time = 0
    for r in range(len(board)):
        for c in range(len(board[r])):
            if board[r][c] in parts_dict:
                position_factor = 1 + r + 1000 * c
                tile_time = parts_dict[board[r][c]][0] * position_factor
                total_time += tile_time
    return total_time


board_p2 = [row[:] for row in board]
board_p2 = search(board_p2)
if board_p2:
    print(get_time(board_p2))
