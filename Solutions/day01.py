int_list = []

with open("input.txt") as f:
    for i in f:
        int_list.append(int(i[0:3]))


def part_one(list): #part one looks for the product of the three most common numbers

    instances = [] #list of each number, once
    instance_counts = [] #the count of each instance at the same index
    id_product = 1

    for i in list:
        if i in instances:
            instance_counts[instances.index(i)] += 1
        else:
            instances.append(i)
            instance_counts.append(1)

    for i in range(3):
        highest_count_index = instance_counts.index(max(instance_counts)) 
        id_product *= instances[highest_count_index]
        instances.pop(highest_count_index)
        instance_counts.pop(highest_count_index)

    return id_product

def part_two(list): #part two looks for the product of the three least common numbers

    instances = [] #list of each number, once
    instance_counts = [] #the count of each instance at the same index
    id_product = 1

    for i in list:
        if i in instances:
            instance_counts[instances.index(i)] += 1
        else:
            instances.append(i)
            instance_counts.append(1)

    for i in range(3):
        highest_count_index = instance_counts.index(min(instance_counts)) 
        id_product *= instances[highest_count_index]
        instances.pop(highest_count_index)
        instance_counts.pop(highest_count_index)

    return id_product


print(part_one(int_list))
print(part_two(int_list))