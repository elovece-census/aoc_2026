from pathlib import Path

values = Path("Day_4_input.txt").read_text().splitlines()

code_list = [line.strip() for line in values]

# PART 1

def check_length(line: str, length: int):
    len_dict = {}
    for i, _ in enumerate(line):
        if line[i] == "?":
            continue
        pattern_spot = i % length
        char_at_pos = line[i]
        if pattern_spot in len_dict.keys() and len_dict[pattern_spot] != char_at_pos:
            return False
        len_dict[pattern_spot] = char_at_pos
    print(f"Length dict for code '{line}': {len_dict}")
    
    return True

def find_minimum_length(line: str, max_length: int):
    for length in range(1, max_length + 1):
        if check_length(line, length):
            return length

length_sum = 0
for code in code_list:
    min_length = find_minimum_length(code, len(code))
    print(f"Minimum length for code '{code}': {min_length}")
    print("----------")
    if min_length is not None:
        length_sum += min_length

print(f"Sum of minimum lengths: {length_sum}")

# PART 2

code_long = ''.join(code_list)
print(f"Combined code: {code_long}")

min_length_long = find_minimum_length(code_long, len(code_long))
print(f"Minimum length for combined code: {min_length_long}")