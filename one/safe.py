rotations = []
with open('nums.txt') as f:
    content = f.readlines()
    for line in content:
        rotations.append(line.strip())
zero_count = 0
current_idx = 1000050
for rotation in rotations:
    direction = rotation[0]
    amount = int(rotation[1:])
    if direction == 'R':
        for tick in range(amount):
            current_idx += 1
            if str(current_idx)[-2:] == '00':
                zero_count += 1
    elif direction == 'L':
        for tick in range(amount):
            current_idx -= 1
            if str(current_idx)[-2:] == '00':
                zero_count += 1
print(zero_count)
