import math
from pathlib import Path

algorithm = [line.strip() for line in Path("Day_8_input.txt").read_text().splitlines()]
    
print(algorithm)

# PART 1

string_start = algorithm[0].split(": ")[1]
length_of_string_start = len(string_start)

password_start_pos = int(algorithm[1].split(": ")[1])

# Each step adds its step number in letters, so the added length is triangular.
steps_needed = 1
string_length = length_of_string_start
# Continue until the generated string passes the start plus a seed-length margin.
while string_length < password_start_pos + length_of_string_start + 1:
    steps_needed += 1
    string_length = length_of_string_start + steps_needed * (steps_needed + 1) // 2
    
print(f"string length: {string_length}, steps needed: {steps_needed}")

whole_string = string_start
for i in range(steps_needed):
    string_length_at_step = length_of_string_start + i * (i + 1) // 2
    print(f"Step {i}: string length = {string_length_at_step}")
    # Step i + 1 copies that many letters, then appends them in reverse.
    slice_at_step = ''.join(reversed(whole_string[i:2*i+1]))
    whole_string += slice_at_step

password_length = int(algorithm[2].split(": ")[1])
password = whole_string[password_start_pos-1:password_start_pos - 1 + password_length]
print(f"Password: {password}")

# PART 2


def reverse_jump_position(p: int, seed_length: int):
    # Estimate the creating step from triangular growth, then correct its bounds.
    N = math.isqrt(1 + 8 * (p - seed_length))
    N = int((N - 1) // 2)
    while not (seed_length + N * (N - 1) // 2 < p <= seed_length + N * (N + 1) // 2):
        if seed_length + N * (N + 1) // 2 < p:
            N = math.isqrt(1 + 8 * (p - seed_length))
            N = int((N - 1) // 2)
            length_after_step_N = seed_length + N * (N + 1) // 2
            if length_after_step_N < p:
                N += 1
        else:
            N -= 1
    length_before_step_N = seed_length + N * (N - 1) // 2
    # The appended block is reversed, mapping its offset back into the old string.
    offset_in_step_N = p - length_before_step_N
    p = 2 * N - offset_in_step_N
    return p


def retrieve_character_at_position(p: int, seed_length: int, whole_string: str) -> str:
    # Follow copied letters backward until reaching the already-built prefix.
    while p > len(whole_string):
        p = reverse_jump_position(p, seed_length)
    return whole_string[p-1]


new_start_pos = int(algorithm[1].split(": ")[1]) + 10**14
# Resolve each requested position independently, preserving password order.
for pos in range(new_start_pos, new_start_pos + password_length):
    char = retrieve_character_at_position(pos, length_of_string_start, whole_string)
    print(f"Character at position {pos}: {char}")
    if pos == new_start_pos + password_length - 1:
        print(
            "Password:",
            ''.join(
                retrieve_character_at_position(p, length_of_string_start, whole_string)
                for p in range(new_start_pos, new_start_pos + password_length)
            )
        )