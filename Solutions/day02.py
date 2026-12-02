with open("input.txt") as f:
    string = f.readline()


def part_one(str): #part one finds the distance traveled with the given program
    colours = "roygbv"
    current = 'r'
    total = 0

    for i in str:
        c_index = colours.index(current) #index of current
        i_index = colours.index(i) #index of i

        if i == current:
            total += 6

        elif c_index < i_index:
            total += (i_index - c_index)
            current = i

        elif c_index > i_index:
            total += len(colours) - (c_index - i_index)
            current = i

    return total


def part_two(str): #part two reorders the program to travel as far as possible
    colours = "rvbgyo"
    count = [0, 0, 0, 0, 0, 0]
    new_string = ""

    for i in str:
        for j in colours:
            if i == j:
                count[colours.index(j)] += 1

    for i in range(len(count)):
        for j in range(count[i]):
            new_string = new_string + colours[i]

    return part_one(new_string)


print(part_one(string))
print(part_two(string))