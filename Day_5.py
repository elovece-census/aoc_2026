#from builtins import open

with open("Day_5_input.txt") as f:
    values = f.read()

button_list = values.split(' ')
print(button_list)

# PART 1
        
def append(display: int, button: str):
    digits = list(str(display))
    if digits != ["0"]:
        digits.append(button[-2])
    else:
        digits[0] = button[-2]
    return int(''.join(digits))

def multiply(display: int, button: str):
    display *= int(button[2])
    return display

def divide(display: int, button: str):
    display //= int(button[2])
    return display

def replace(display: int, A: str, B: str):
    digits = list(str(display))
    while A in digits:
        digits[digits.index(A)] = str(B)
    return int(''.join(digits))

def octal(display: int):
    octal_display = oct(display)
    octal_display = list(str(octal_display[2:]))
    octal_display = ''.join(octal_display)
    display = int(octal_display)
    return display

def backspace(display: int):
    digits = list(str(display))[:-1]
    if not digits:
        digits = ["0"]
    return int(''.join(digits))

reached_values = set([0])
display_set = set([0])

num_presses = 0
while num_presses < 3:
    obtained_values = set()
    for num in display_set:
        for button in button_list:
            if "oct" in button:
                num_oct = octal(num)
                obtained_values.add(num_oct)
            elif "bksp" in button:
                num_bksp = backspace(num)
                obtained_values.add(num_bksp)
            elif "*" in button:
                num_mult = multiply(num, button)
                obtained_values.add(num_mult)
            elif "/" in button:
                num_div = divide(num, button)
                obtained_values.add(num_div)
            elif "->" in button:
                num_rep = replace(num, button[1], button[-2])
                obtained_values.add(num_rep)
            else:
                num_app = append(num, button)
                obtained_values.add(num_app)
    reached_values.update(obtained_values)
    display_set = obtained_values.copy()
    num_presses += 1

print(reached_values)
print(sum(reached_values))

# PART 2

reached_values_p2 = set([0])
display_set_p2 = set([0])

while display_set_p2:
    obtained_values = set()
    for num in display_set_p2:
        for button in button_list:
            if "oct" in button:
                num_oct = octal(num)
                if len(str(num_oct)) <= 4 and num_oct not in reached_values_p2:
                    obtained_values.add(num_oct)
            elif "bksp" in button:
                num_bksp = backspace(num)
                if len(str(num_bksp)) <= 4 and num_bksp not in reached_values_p2:
                    obtained_values.add(num_bksp)
            elif "*" in button:
                num_mult = multiply(num, button)
                if len(str(num_mult)) <= 4 and num_mult not in reached_values_p2:
                    obtained_values.add(num_mult)
            elif "/" in button:
                num_div = divide(num, button)
                if len(str(num_div)) <= 4 and num_div not in reached_values_p2:
                    obtained_values.add(num_div)
            elif "->" in button:
                num_rep = replace(num, button[1], button[-2])
                if len(str(num_rep)) <= 4 and num_rep not in reached_values_p2:
                    obtained_values.add(num_rep)
            else:
                num_app = append(num, button)
                if len(str(num_app)) <= 4 and num_app not in reached_values_p2:
                    obtained_values.add(num_app)
    reached_values_p2.update(obtained_values)
    display_set_p2 = obtained_values.copy()

print(reached_values_p2)
print(sum(reached_values_p2))