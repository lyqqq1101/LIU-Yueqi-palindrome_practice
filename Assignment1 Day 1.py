def password():
    dial = 50
    count_zero = 0

    with open('input.txt','r') as q:
        for line in q:
            direction = line[0]
            steps = int(line[1:])

            if direction == 'L':
                dial = (dial - steps) % 100
            else: # 'R'
                dial = (dial + steps) % 100

            if dial == 0:
                count_zero += 1
    return count_zero
print(password())