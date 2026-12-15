from collections import Counter

with open("Day_1_input.txt") as f:
    values = f.readlines()
    
values_list = [line.strip() for line in values]
print(values_list[:5])

# PART 1
most_common = Counter(values_list).most_common(3)
print(most_common)

product = 1
for num, _ in most_common:
    product *= int(num)

print(product)

# PART 2
least_common = Counter(values_list).most_common()[:-4:-1]
print(least_common)

product = 1
for num, _ in least_common:
    product *= int(num)

print(product)