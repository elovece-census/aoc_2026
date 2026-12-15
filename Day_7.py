with open("Day_7_input.txt") as f:
    instructions = f.read().splitlines()

print(instructions[:5])

# PART 1

shovel_match = [instruction for instruction in instructions if "SHOVEL" in instruction]
print(shovel_match)

absolute_coords = {
    (instruction.split(" is")[0],
     tuple(map(int, (instruction.split("at ")[1]).split(","))))
    for instruction in instructions if " is at" in instruction
}
print(list(absolute_coords)[:5])

offsets = {
    ((instruction.split(" is ")[0], instruction.split(" from ")[1]),
     instruction.split("is ")[1].split(" from")[0])
    for instruction in instructions if " is " in instruction and " from" in instruction
}
print(list(offsets)[:5])

offset_starts = {
    key[0] for key, _ in offsets if key[0] is not None
}

midpoints = {
    (instruction.split(" is")[0],
     tuple((instruction.split(" between ")[1].split(" and ")[0],
            instruction.split(" and ")[1].split(" is")[0])))
    for instruction in instructions if "between" in instruction
}
print(list(midpoints)[:5])

ac_dict = {key: value for key, value in absolute_coords}
offsets_dict = {key: value for key, value in offsets}
midpoints_dict = {key: value for key, value in midpoints}

print(ac_dict)
print(offsets_dict)
print(midpoints_dict)

resolved_coords: dict[str, tuple[int | float, ...]] = {}

def resolve_coords(ins: str) -> tuple[int | float, ...] | None:
    if ins in resolved_coords:  # Already cached
        return resolved_coords[ins]
    if ins in ac_dict.keys():  # Not cached, directly in absolute coordinates
        resolved_coords[ins] = ac_dict[ins]
        return resolved_coords[ins]
    if ins in offset_starts:  # Not cached, resolve using offsets
        key, value = next(((k, v) for k, v in offsets_dict.items() if k[0] == ins), (None, None))
        if key is None or value is None:
            return None
        coords = resolve_coords(key[1])
        if not isinstance(coords, tuple):
            return None
        start_coords = [coord for coord in coords if isinstance(coord, (int, float))]
        directions = value.split(",")
        for i in range(2):
            if directions[i].startswith("+"):
                start_coords[i] = start_coords[i] + int(directions[i][1:])
            elif directions[i].startswith("-"):
                start_coords[i] = start_coords[i] - int(directions[i][1:])
        resolved_coords[ins] = tuple(start_coords)
        return resolved_coords[ins]
    if ins in midpoints_dict.keys():  # Not cached, resolve using midpoints
        value = midpoints_dict[ins]
        resolved_coords_1 = resolve_coords(value[0])
        resolved_coords_2 = resolve_coords(value[1])
        if isinstance(resolved_coords_1, tuple) and isinstance(resolved_coords_2, tuple):
            midpoint = tuple((float(c1) + float(c2)) / 2 for c1, c2 in zip(resolved_coords_1, resolved_coords_2))
            resolved_coords[ins] = midpoint
            return resolved_coords[ins]
    return None

shovel_coords = resolve_coords("SHOVEL")
if shovel_coords is not None:
    resolved_coords["SHOVEL"] = shovel_coords
    print(f"shovel coords: {int(shovel_coords[0])},{int(shovel_coords[1])}")
    
# PART 2

print(list(offsets)[:5])

for rule in instructions:
    if " from " in rule:
        parts = rule.split(" from ")
        target = parts[0].split(" is ")[0]
        source = parts[1]
        source_coords = resolve_coords(source)
        if source_coords is not None:
            resolved_coords[target] = source_coords
            print(f"{target} coords: {int(source_coords[0])},{int(source_coords[1])}")
        x_source = int(source_coords[0]) if source_coords is not None else None
        y_source = int(source_coords[1]) if source_coords is not None else None
        x_target = int(resolved_coords[target][0]) if target in resolved_coords else None
        y_target = int(resolved_coords[target][1]) if target in resolved_coords else None
        print(f"{target} x: {x_target}, y: {y_target}")
        print(f"{source} x: {x_source}, y: {y_source}")
        if x_source is None and x_target is not None:
            