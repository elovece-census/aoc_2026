with open("Day_2_input.txt") as f:
    values = f.read().splitlines()

values_list = [letter for line in values for letter in line]
print(f"Total number of values: {len(values_list)}")

# PART 1
colors = ["r", "o", "y", "g", "b", "v"]
color_positions = {color: i for i, color in enumerate(colors)}
FULL_CYCLE_LENGTH = len(color_positions)
current_color = "r"
current_index = 0
distance = 0
for _ in values_list:
    current_position = color_positions[current_color]
    if current_index + 1 >= len(values_list):
        break
    next_color = values_list[current_index + 1]
    next_position = color_positions[next_color]
    forward_distance = (
        (next_position - current_position) % FULL_CYCLE_LENGTH
        if current_color != next_color
        else FULL_CYCLE_LENGTH
    )
    distance += forward_distance
    current_index += 1
    current_color = next_color
    
print(f"Total distance: {distance}")