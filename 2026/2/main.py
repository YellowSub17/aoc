


def create_dist_dict():

    dists = {}

    colors = 'roygbv'

    for i, color1 in enumerate(colors):
        dists[color1]={}
        for j, color2 in enumerate(colors):
            pos1 = i
            pos2 = j
            dists[color1][color2] = 6 if color1==color2 else (j-i) %6

    return dists


def count_colors_in_path(path):
    counts = {}

    colors = 'roygbv'

    for color in colors:
        counts[color] = path.count(color)

    return counts


def get_next_best_color(current_color):
    dists = create_dist_dict()



















def part1():


    #6:00 to 6:26


    with open('./input.prod') as f:
        contents = f.read().split('\n')[:-1][0]


    contents = 'r'+contents


    dists = create_dist_dict()
    # print(dists)
    # print('####')
    pair0 = contents[:-1]
    pair1 = contents[1:]
    # print(contents)
    count = 0
    for i, j in zip(pair0,pair1):
        # print(i, j, dists[i][j])
        count += dists[i][j]
    print(count)





def part2():

   ## 6:29 - 7:07


    with open('./input.prod') as f:
        contents = f.read().split('\n')[:-1][0]

    # contents = 'roygbvroygbvroygbv'
    color_counts = count_colors_in_path(contents)
    dists = create_dist_dict()

    current_color = 'r'

    dist_count =0

    while color_counts != {}:
        # breakpoint()
        proposed_dist=-1
        proposed_color = 'x'


        print(color_counts)

        for color in color_counts.keys():

            if color_counts[color] <=0:
                print(f'\tskipping {color}, no counts')
                continue



            print(f'\t{current_color} to {color}: {dists[current_color][color]}')
            if dists[current_color][color] > proposed_dist:
                print('\t\tnew greatest distance')
                proposed_dist = dists[current_color][color]
                proposed_color = color

        if proposed_color =='x':
            break
        else:

        # breakpoint()

            dist_count +=proposed_dist
            color_counts[proposed_color]-=1
            current_color = proposed_color

            print(f'\t{dist_count=}')

    print(dist_count)


















part2()
