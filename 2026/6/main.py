

import numpy as np
import matplotlib.pyplot as plt

#load ids
with open('./input.prod') as f:
    contents = f.read().split('\n')[:-1]

w_conns = {}


for line in contents:
    line_parts = line.split('-')
    lhs_id = int(line_parts[0])


    rhs_ids  = list(map(int, line_parts[1].split(',')))

    if lhs_id not in w_conns:
        w_conns[lhs_id] = []

    w_conns[lhs_id].extend(rhs_ids)

    for rhs_id in rhs_ids:
        if rhs_id not in w_conns:
            w_conns[rhs_id] =[]

        w_conns[rhs_id].extend([lhs_id])




#sort corners, middles, sides
corners = []
sides = []
middles = []

for w_conn in w_conns:
    if len(w_conns[w_conn])==2:
        corners.append(w_conn)

    elif len(w_conns[w_conn])==3:
        sides.append(w_conn)

    elif len(w_conns[w_conn])==4:
        middles.append(w_conn)



print('corners', corners)

NX = int(np.sqrt( len(corners)+len(sides)+len(middles)))




#trace edge
proc_queue = corners + sides

current_node = proc_queue.pop(0)

path = [current_node]


count = 0

while len(proc_queue)>0:
    # print(f'CURRENT NODE: {current_node}')

    if current_node in corners:
        print(f'\tFound corner: {current_node}')

    poss_ns = w_conns[current_node]
    # print('\tposs_n:', poss_ns)

    next_n = None

    for poss_n in poss_ns:
        if poss_n in path: continue
        elif poss_n in middles: continue
        next_n = poss_n

    if next_n is not None:
        current_node = next_n
        path.append(current_node)
    else:
        break


print('path:', path)

grid = np.zeros( (NX, NX))


#fill edge
grid[0,:] = path[0:NX]
grid[1:,-1] = path[NX:NX*2-1]
grid[-1,:-1] = path[NX*2-1:NX*3-2][::-1]
grid[1:-1,0] = path[NX*3-2:][::-1]


#fill middles:


used_middles = set()

for ix in range(1,NX):
    for iy in range(1, NX):

        proc_queue = set(middles) -used_middles

        top_n = grid[iy-1,ix]
        left_n = grid[iy, ix-1]

        for proc in proc_queue:
            if top_n in w_conns[proc] and left_n in w_conns[proc]:
                grid[iy, ix] = proc
                used_middles.add(proc)



print(grid[NX//2, NX//2])


##part 2




target_coords =np.array([ [47, 30,], [29, 59,], [56, 35]])

def check_grid(grid):

    coords123 = np.array(
        [np.array(np.where(grid==1)).T[0],
        np.array(np.where(grid==2)).T[0],
        np.array(np.where(grid==3)).T[0]]
        )
    # print(coords123)


    dx = coords123[0, 0] - 47
    dy = coords123[0, 1] - 30


    d_coords123 = coords123 - np.array([[dx,dy],[dx,dy],[dx,dy]])

    if np.all(target_coords==d_coords123):
        return True, dx, dy, coords123
    else:
        return False, -1, -1, coords123








plt.imshow(grid)



count = 0

while True:

    #check grid in intiial state
    if check_grid(grid)[0]:
        break

    #check the transposed grid
    grid = grid.T
    if check_grid(grid)[0]:
        break

    #transpose back and rotate it for the next state
    grid = grid.T
    grid = np.rot90(grid)

    # count +=1
    # if count>100:
        # break






plt.figure()
plt.imshow(grid)


_, dx, dy, coords123 = check_grid(grid)



plt.plot(coords123[:, 0], coords123[:,1], 'r.')


plt.plot(coords123[:, 0]-dx, coords123[:,1]-dy, 'bo')
plt.plot(target_coords[:, 0], target_coords[:,1], 'r.')

grid2026 = np.where(grid==2026)
print(dx,dy)

print(grid2026)

print(grid2026[0]-dx, grid2026[1]-dy)


plt.show()

















