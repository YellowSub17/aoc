



with open('./input.prod') as f:
    contents = f.read().split('\n')[:-1]



instructions = {}

for line in contents:
    lhs, rhs = line.split(' is ')

    if lhs not in instructions:
        instructions[lhs]=[]

    if rhs[:2] =='at':
        loc_statement = rhs.split(' ')[1]
        lx, ly = tuple(map(int, loc_statement.split(',')))
        instructions[lhs].append(('point', lx, ly))
    elif rhs[0] == '-' or rhs[0] =='+':
        trans_statement =  rhs.split(' ')
        tx, ty = tuple(map(int, trans_statement[0].split(',')))
        t_from = trans_statement[-1]
        instructions[lhs].append(('translation', tx, ty, t_from))

        if t_from not in instructions:
            instructions[t_from] = []
        instructions[t_from].append(('translation', -tx, -ty, lhs))



    elif rhs[0]=='b':
        bet_statement = rhs.split(' ')
        p1, p2 = bet_statement[1], bet_statement[3]

        instructions[lhs].append(('average', p1,p2))


        if p2 not in instructions:
            instructions[p2] = []
        instructions[p2].append(('outer', lhs, p1))

        if p1 not in instructions:
            instructions[p1] = []
        instructions[p1].append(('outer', lhs, p2))




# for i in instructions:
    # print(i, instructions[i])

print(len(instructions))

print('X' in instructions)


known_locs = {}

def find_location(LOC, count=0, stack=[]):

    if LOC in stack:
        return None, None
    stack.append(LOC)


    # if count>100:
        # return None, None
    print(f'Finding {LOC}...')

    if LOC not in instructions:
        print(f'\tLocation not found in instructions.')
        return None, None

    if LOC in known_locs:

        print(f'\tLocation found in known locations.')
        return known_locs[LOC]


    loc_statements = instructions[LOC][:]
    print(f'\tFound {len(loc_statements)} statements:')

    r = (None, None)

    while len(loc_statements)>0:
        count +=1
        loc_statement = loc_statements.pop(0)
        print(f'\t\t[{LOC}] Trying {loc_statement}')




        if loc_statement[0]=='point':
            known_locs[LOC]  = loc_statement[1], loc_statement[2]

            r=loc_statement[1], loc_statement[2]
            break

        elif loc_statement[0]=='translation':
            px, py = find_location(loc_statement[3], count=count+1, stack=stack)
            if (px, py) != (None, None):
                known_locs[LOC]  = px+loc_statement[1], py+loc_statement[2]
                r=px+loc_statement[1], py+loc_statement[2]
                break

        elif loc_statement[0]=='average':
            p1x, p1y = find_location(loc_statement[1], count=count+1, stack=stack)
            p2x, p2y = find_location(loc_statement[2], count=count+1, stack=stack)

            if (p1x, p1y) != (None, None) and (p2x, p2y) != (None, None):
                known_locs[LOC]  = (p1x+p2x)//2, (p1y+p2y)//2
                r=(p1x+p2x)//2, (p1y+p2y)//2
                break



        elif loc_statement[0]=='outer':

            middle_x, middle_y = find_location(loc_statement[1],count=count+1, stack=stack)
            outer_x, outer_y = find_location(loc_statement[2], count=count+1, stack=stack)

            if (middle_x, middle_y) != (None, None) and (outer_x, outer_y) != (None, None):

                dx = middle_x-outer_x
                dy = middle_y-outer_y

                r= middle_x+dx, middle_y+dy
                break


    print(f'\t\tReturning {r}')
    return r



Finding MVD...
	Found 2 statements:
		[MVD] Trying ('point', 12416, 9395)
		Returning (12416, 9395)
		[SVV] Trying ('outer', 'SGSVC', 'WDWWN')





# print(find_location('SHOVEL'))
print(find_location('X'))


# print(len(known_locs))

# proc_queue = list()
# old_proc_queue = []

# count = 0

# while len(proc_queue)>0:
    # count +=1

    # proc_loc = proc_queue.pop(0)

    # if find_location(proc_loc) == (None, None):
        # proc_queue.append(proc_loc)

    # if count%len(proc_queue)==0:
        # if old_proc_queue ==proc_queue:
            # break
        # else:
            # old_proc_queue = proc_queue[:]



# print(len(known_locs))

# exit()



# outer_proc_queue = list(outers.keys())

# old_proc_queue = []
# count=0

# while len(outer_proc_queue)>0:
    # count+=1
    # if count>10000:
        # break
# #     if count%len(outer_proc_queue)==0:
        # # if old_proc_queue ==outer_proc_queue:
            # # break
        # # else:
            # # old_proc_queue = outer_proc_queue[:]








    # p1 = outer_proc_queue.pop(0)

    # lhs, p2 = outers[p1]


    # #if all three points are known, we dont need to process this set
    # if p1 in known_locs and p2 in known_locs and lhs in known_locs:
        # # print(count, p1 in known_locs and p2 in known_locs and lhs in known_locs)
        # continue


    # #we have to know the middle point, but we might learn it later,
    # #so add it back to the queue
    # if lhs not in known_locs:

        # outer_proc_queue.append(p1)
        # # print(count,'#', lhs,lhs not in known_locs)
        # continue

    # #we have to know p1 to project it to p2 (p1/p2 is added symetrically above)
    # if p1 not in known_locs:

        # # print(count,'$', p1,lhs not in known_locs)
        # outer_proc_queue.append(p1)
        # continue

    # dx =  known_locs[lhs][0] - known_locs[p1][0]
    # dy =  known_locs[lhs][1] - known_locs[p1][1]


    # p2_procjection = (known_locs[lhs][0]+dx, known_locs[lhs][1]+dy)

    # known_locs[p2] = p2_procjection



# print(len(known_locs))



# proc_queue = list(all_locations)
# old_proc_queue = []

# count = 0

# while len(proc_queue)>0:
    # count +=1

    # proc_loc = proc_queue.pop(0)

    # if find_location(proc_loc) == (None, None):
        # proc_queue.append(proc_loc)

    # if count%len(proc_queue)==0:
        # if old_proc_queue ==proc_queue:
            # break
        # else:
            # old_proc_queue = proc_queue[:]



# print(len(known_locs))






