


def part1():

    ids = list(map(int, contents))

    counts = {}

    for i in ids:
        if i not in counts.keys():
            counts[i] = 1
        else:
            counts[i] +=1


    sorted_keys = sorted(counts.keys(), key=lambda x: counts[x])
    sorted_keys.reverse()
    print(sorted_keys[0]*sorted_keys[1]*sorted_keys[2])

def part2():

    ids = list(map(int, contents))

    counts = {}

    for i in ids:
        if i not in counts.keys():
            counts[i] = 1
        else:
            counts[i] +=1


    sorted_keys = sorted(counts.keys(), key=lambda x: counts[x])
    print(sorted_keys[0]*sorted_keys[1]*sorted_keys[2])





with open('./input.prod') as f:
    contents = f.read().split('\n')[:-1]


part2()







# print(counts)
# print(sorted(counts.keys(), key=lambda x: counts[x]))





