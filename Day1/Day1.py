position = 50
max_position = 99
min_position = 0
count_zero = 0

length = max_position - min_position + 1

with open("Day1/moves.txt") as f:
    for line in f:
        direction = line.strip()[0]
        value = int(line.strip()[1:])

        if direction == 'L':
            position = (position - value - min_position) % length + min_position
        elif direction == 'R':
            position = (position + value - min_position) % length + min_position

        if position == 0:
            count_zero += 1
    
    print("Zeros:", count_zero)
