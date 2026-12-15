with open("Day_11_input.txt") as f:
    instructions = [line.strip() for line in f.read().split("\n")]
    
print(instructions)

# PART 1


def add(value: int) -> None:
    global acc
    acc += value


acc = 2026

for line in instructions:
    if "if" in line:
        if eval(line.split(" if ")[1]):
            if " + " in line.split(" if ")[0]:
                add(int(line.split(" if ")[0].split(" + ")[1]))
            elif " - " in line.split(" if ")[0]:
                left_operand = int(line.split(" if ")[0].split("=")[1].split(" - ")[0])
                acc = left_operand - acc
    elif " + " in line:
        add(int(line.split(" + ")[1]))
    elif " - " in line:
        left_operand = int(line.split(" = ")[1].split(" - ")[0])
        acc = left_operand - acc

print(acc)
