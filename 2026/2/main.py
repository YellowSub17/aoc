


def create_dist_dict():
    colors = 'roygbv'

    dists = {}

    for i, color1 in enumerate(colors):
        dists[color1]={}
        for j, color2 in enumerate(colors):
            pos1 = i
            pos2 = j
            dists[color1][color2] = 6 if color1==color2 else (j-i) %6

    return dists















def part1():


    #6:00 to 6:26


    with open('./input.prod') as f:
        contents = f.read().split('\n')[:-1][0]





    contents = 'r'+contents


    dists = create_dist_dict()
    print(dists)
    print('####')

    pair0 = contents[:-1]
    pair1 = contents[1:]
    print(contents)
    count = 0
    for i, j in zip(pair0,pair1):
        print(i, j, dists[i][j])
        count += dists[i][j]
    print(count)

def part2():
    pass








part1()
