



with open('./input.prod') as f:
    contents = f.read().split('\n')[:-1]




class Point:

    def __init__(self, code, position=None, translation=None, between=None, outer=None):

        self.code = code
        self.position = position
        self.translation = translation #| (code, x, y)
        self.between = between # (code1, code2)
        self.outer = outer # (middle_code, other_outer)

    def __str__(self):
        s = ''
        s+=f'Point: {self.code}\n'
        if self.position == None:
            s+='Position: Unknown\n'
        else:
            s+=f'Position: {self.position}\n'

        if self.translation != None:
            s+=f'Translation: {self.translation}\n'

        if self.between != None:
            s+=f'Between: {self.between}\n'



        return s


points = {}


for line in contents:
    lhs, rhs = line.split(' is ')

    if rhs[:2] =='at':
        loc_statement = rhs.split(' ')[1]
        lx, ly = tuple(map(int, loc_statement.split(',')))

        if lhs not in points:
            points[lhs] = Point(lhs, position=(lx,ly))
        else:
            points[lhs].position = (lx,ly)



    elif rhs[0] == '-' or rhs[0] =='+':
        trans_statement =  rhs.split(' ')
        dx, dy = tuple(map(int, trans_statement[0].split(',')))
        t_from = trans_statement[-1]


        if lhs not in points:
            points[lhs] = Point(lhs, translation=(t_from, dx,dy))
        else:
            points[lhs].translation = (t_from, dx, dy)

#         if t_from not in points:
            # points[t_from] = Point(t_from, translation=(lhs, -dx, -dy))
        # else:
            # points[t_from].translation = (lhs, -dx, -dy)



    elif rhs[0]=='b':
        bet_statement = rhs.split(' ')
        outer1, outer2 = bet_statement[1], bet_statement[3]

        if lhs not in points:
            points[lhs] = Point(lhs, between=(outer1, outer2))
        else:
            points[lhs].between=(outer1, outer2)

        if outer1 not in points:
            points[outer1] = Point(outer1, outer=(lhs, outer2))
        else:
            points[outer1].outer = (lhs, outer2)

        if outer2 not in points:
            points[outer2] = Point(outer2, outer=(lhs, outer1))
        else:
            points[outer2].outer = (lhs, outer1)



for point in points:
    print(points[point])




def find_location(LOC):


    print(f'Finding {LOC}...')



    p = points[LOC]

    if p.position != None:
        print(f'\t[{LOC}] Position known! {p.position}')
        return p.position

    elif p.translation !=None:
        print(f'\t[{LOC}] Calculating translation. {p.translation}')
        t_from, dx, dy = p.translation

        t_from_x, t_from_y = find_location(t_from)

        p.position = t_from_x+dx, t_from_y+dy

        print(f'\t[{LOC}] Returning {p.position}')
        return p.position

    elif p.between != None:

        print(f'\t[{LOC}] Calculating average. {p.between}')

        outer1, outer2 = p.between

        outer1_x, outer1_y = find_location(outer1)

        outer2_x, outer2_y = find_location(outer2)

        p.position = (outer1_x+outer2_x)//2, (outer1_y+outer2_y)//2,

        print(f'\t[{LOC}] Returning {p.position}')
        return p.position



print(find_location('X'))













# print(len(instructions))

# print('X' in instructions)


# known_locs = {}

# def find_location(LOC):

    # if LOC in stack:
        # return None, None
    # stack.append(LOC)


    # # if count>100:
        # # return None, None
    # print(f'Finding {LOC}...')

    # if LOC not in instructions:
        # print(f'\tLocation not found in instructions.')
        # return None, None

    # if LOC in known_locs:

        # print(f'\tLocation found in known locations.')
        # return known_locs[LOC]


    # loc_statements = instructions[LOC][:]
    # print(f'\tFound {len(loc_statements)} statements:')

    # r = (None, None)

    # while len(loc_statements)>0:
        # count +=1
        # loc_statement = loc_statements.pop(0)
        # print(f'\t\t[{LOC}] Trying {loc_statement}')




        # if loc_statement[0]=='point':
            # known_locs[LOC]  = loc_statement[1], loc_statement[2]

            # r=loc_statement[1], loc_statement[2]
            # break

        # elif loc_statement[0]=='translation':
            # px, py = find_location(loc_statement[3], count=count+1, stack=stack)
            # if (px, py) != (None, None):
                # known_locs[LOC]  = px+loc_statement[1], py+loc_statement[2]
                # r=px+loc_statement[1], py+loc_statement[2]
                # break

        # elif loc_statement[0]=='average':
            # p1x, p1y = find_location(loc_statement[1], count=count+1, stack=stack)
            # p2x, p2y = find_location(loc_statement[2], count=count+1, stack=stack)

            # if (p1x, p1y) != (None, None) and (p2x, p2y) != (None, None):
                # known_locs[LOC]  = (p1x+p2x)//2, (p1y+p2y)//2
                # r=(p1x+p2x)//2, (p1y+p2y)//2
                # break



        # elif loc_statement[0]=='outer':

            # middle_x, middle_y = find_location(loc_statement[1],count=count+1, stack=stack)
            # outer_x, outer_y = find_location(loc_statement[2], count=count+1, stack=stack)

            # if (middle_x, middle_y) != (None, None) and (outer_x, outer_y) != (None, None):

                # dx = middle_x-outer_x
                # dy = middle_y-outer_y

                # r= middle_x+dx, middle_y+dy
                # break


    # print(f'\t\tReturning {r}')
    # return r



# Finding MVD...
	# Found 2 statements:
		# [MVD] Trying ('point', 12416, 9395)
		# Returning (12416, 9395)
		# [SVV] Trying ('outer', 'SGSVC', 'WDWWN')





# # print(find_location('SHOVEL'))
# print(find_location('X'))


# # print(len(known_locs))

# # proc_queue = list()
# # old_proc_queue = []

# # count = 0

# # while len(proc_queue)>0:
    # # count +=1

    # # proc_loc = proc_queue.pop(0)

    # # if find_location(proc_loc) == (None, None):
        # # proc_queue.append(proc_loc)

    # # if count%len(proc_queue)==0:
        # # if old_proc_queue ==proc_queue:
            # # break
        # # else:
            # # old_proc_queue = proc_queue[:]



# # print(len(known_locs))

# # exit()



# # outer_proc_queue = list(outers.keys())

# # old_proc_queue = []
# # count=0

# # while len(outer_proc_queue)>0:
    # # count+=1
    # # if count>10000:
        # # break
# # #     if count%len(outer_proc_queue)==0:
        # # # if old_proc_queue ==outer_proc_queue:
            # # # break
        # # # else:
            # # # old_proc_queue = outer_proc_queue[:]








    # # p1 = outer_proc_queue.pop(0)

    # # lhs, p2 = outers[p1]


    # # #if all three points are known, we dont need to process this set
    # # if p1 in known_locs and p2 in known_locs and lhs in known_locs:
        # # # print(count, p1 in known_locs and p2 in known_locs and lhs in known_locs)
        # # continue


    # # #we have to know the middle point, but we might learn it later,
    # # #so add it back to the queue
    # # if lhs not in known_locs:

        # # outer_proc_queue.append(p1)
        # # # print(count,'#', lhs,lhs not in known_locs)
        # # continue

    # # #we have to know p1 to project it to p2 (p1/p2 is added symetrically above)
    # # if p1 not in known_locs:

        # # # print(count,'$', p1,lhs not in known_locs)
        # # outer_proc_queue.append(p1)
        # # continue

    # # dx =  known_locs[lhs][0] - known_locs[p1][0]
    # # dy =  known_locs[lhs][1] - known_locs[p1][1]


    # # p2_procjection = (known_locs[lhs][0]+dx, known_locs[lhs][1]+dy)

    # # known_locs[p2] = p2_procjection



# # print(len(known_locs))



# # proc_queue = list(all_locations)
# # old_proc_queue = []

# # count = 0

# # while len(proc_queue)>0:
    # # count +=1

    # # proc_loc = proc_queue.pop(0)

    # # if find_location(proc_loc) == (None, None):
        # # proc_queue.append(proc_loc)

    # # if count%len(proc_queue)==0:
        # # if old_proc_queue ==proc_queue:
            # # break
        # # else:
            # # old_proc_queue = proc_queue[:]



# # print(len(known_locs))






