


#07:11 - 07:35

with open('./input.prod') as f:
    contents = f.read().split('\n')[:-1]


instructions = {}

for line in contents:
    lhs, rhs = line.split(' is ')
    print(lhs, rhs)

    if rhs[:2] =='at':
        loc_statement = rhs.split(' ')[1]
        lx, ly = tuple(map(int, loc_statement.split(',')))
        instructions[lhs] = ('point', lx, ly)
    elif rhs[0] == '-' or rhs[0] =='+':
        trans_statement =  rhs.split(' ')
        tx, ty = tuple(map(int, trans_statement[0].split(',')))
        t_from = trans_statement[-1]
        instructions[lhs] = ('translation', tx, ty, t_from)


    elif rhs[0]=='b':
        bet_statement = rhs.split(' ')
        p1, p2 = bet_statement[1], bet_statement[3]

        instructions[lhs] = ('average', p1,p2)






def find_location(LOC):
    loc_statement = instructions[LOC]

    if loc_statement[0]=='point':
        return loc_statement[1], loc_statement[2]

    elif loc_statement[0]=='translation':
        px, py = find_location(loc_statement[3])
        return px+loc_statement[1], py+loc_statement[2]

    elif loc_statement[0]=='average':
        p1x, p1y = find_location(loc_statement[1])
        p2x, p2y = find_location(loc_statement[2])
        return (p1x+p2x)//2, (p1y+p2y)//2




# print(find_location('SHOVEL'))
print(find_location('TBMM'))




# print(instructions)









def part1():
    pass

def part2():
    pass






# print(contents)

