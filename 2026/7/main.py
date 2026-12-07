


#07:11 - 07:35

with open('./input.prod') as f:
    contents = f.read().split('\n')[:-1]

all_locations = set()


instructions = {}
outers = {}

for line in contents:
    lhs, rhs = line.split(' is ')
    # print(lhs, rhs)
    all_locations.add(lhs)

    if rhs[:2] =='at':
        loc_statement = rhs.split(' ')[1]
        lx, ly = tuple(map(int, loc_statement.split(',')))
        instructions[lhs] = ('point', lx, ly)
    elif rhs[0] == '-' or rhs[0] =='+':
        trans_statement =  rhs.split(' ')
        tx, ty = tuple(map(int, trans_statement[0].split(',')))
        t_from = trans_statement[-1]
        instructions[lhs] = ('translation', tx, ty, t_from)

        all_locations.add(t_from)


    elif rhs[0]=='b':
        bet_statement = rhs.split(' ')
        p1, p2 = bet_statement[1], bet_statement[3]

        all_locations.add(p1)
        all_locations.add(p2)

        instructions[lhs] = ('average', p1,p2)




        outers[p1] = (lhs, p2)
        outers[p2] = (lhs, p1)






known_locs = {}

def find_location(LOC):

    if LOC not in instructions:
        return None, None

    loc_statement = instructions[LOC]
    if LOC in known_locs:
        return known_locs[LOC]

    if loc_statement[0]=='point':
        known_locs[LOC]  = loc_statement[1], loc_statement[2]
        return loc_statement[1], loc_statement[2]

    elif loc_statement[0]=='translation':
        px, py = find_location(loc_statement[3])
        if (px, py) == (None, None):
            return (None, None)
        known_locs[LOC]  = px+loc_statement[1], py+loc_statement[2]
        return px+loc_statement[1], py+loc_statement[2]

    elif loc_statement[0]=='average':
        p1x, p1y = find_location(loc_statement[1])
        p2x, p2y = find_location(loc_statement[2])

        if (p1x, p1y) == (None, None):
            return (None, None)
        if (p2x, p2y) == (None, None):
            return (None, None)
        known_locs[LOC]  = (p1x+p2x)//2, (p1y+p2y)//2
        return (p1x+p2x)//2, (p1y+p2y)//2




print(find_location('SHOVEL'))
print(find_location('X'))

print(len(known_locs))

proc_queue = list(all_locations)
old_proc_queue = []

count = 0

while len(proc_queue)>0:
    count +=1

    proc_loc = proc_queue.pop(0)

    if find_location(proc_loc) == (None, None):
        proc_queue.append(proc_loc)

    if count%len(proc_queue)==0:
        if old_proc_queue ==proc_queue:
            break
        else:
            old_proc_queue = proc_queue[:]



print(len(known_locs))



outer_proc_queue = list(outers.keys())

old_proc_queue = []
count=0

while len(outer_proc_queue)>0:
    count+=1
    if count>10000:
        break
#     if count%len(outer_proc_queue)==0:
        # if old_proc_queue ==outer_proc_queue:
            # break
        # else:
            # old_proc_queue = outer_proc_queue[:]








    p1 = outer_proc_queue.pop(0)

    lhs, p2 = outers[p1]


    #if all three points are known, we dont need to process this set
    if p1 in known_locs and p2 in known_locs and lhs in known_locs:
        # print(count, p1 in known_locs and p2 in known_locs and lhs in known_locs)
        continue


    #we have to know the middle point, but we might learn it later,
    #so add it back to the queue
    if lhs not in known_locs:

        outer_proc_queue.append(p1)
        # print(count,'#', lhs,lhs not in known_locs)
        continue

    #we have to know p1 to project it to p2 (p1/p2 is added symetrically above)
    if p1 not in known_locs:

        # print(count,'$', p1,lhs not in known_locs)
        outer_proc_queue.append(p1)
        continue

    dx =  known_locs[lhs][0] - known_locs[p1][0]
    dy =  known_locs[lhs][1] - known_locs[p1][1]


    p2_procjection = (known_locs[lhs][0]+dx, known_locs[lhs][1]+dy)

    known_locs[p2] = p2_procjection



print(len(known_locs))



proc_queue = list(all_locations)
old_proc_queue = []

count = 0

while len(proc_queue)>0:
    count +=1

    proc_loc = proc_queue.pop(0)

    if find_location(proc_loc) == (None, None):
        proc_queue.append(proc_loc)

    if count%len(proc_queue)==0:
        if old_proc_queue ==proc_queue:
            break
        else:
            old_proc_queue = proc_queue[:]



print(len(known_locs))






