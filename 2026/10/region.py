
import numpy as np
import itertools

# map_key = {'#':1, '.':0, '@':2, 'S':3}
DIRECTIONS = {'N': [-1, 0], 'E':[0,1], 'S':[1,0], 'W':[0,-1]}

class Region:

    def __init__(self, s):
        self.s =s

        rows = self.s.split('\n')
        self.arr = []
        for row in rows:
            self.arr.append(np.array(list(row)))
        self.arr = np.array(self.arr)


        self.n_rows, self.n_cols = self.arr.shape

        walls =[]
        for i_col in range(self.n_cols):
            if np.all(self.arr[:,i_col] =="#"):
               walls.append(i_col)

        self.mazes = []

        for lh_wall, rh_wall in itertools.pairwise(walls):
            self.mazes.append(Maze(self.arr[:, lh_wall:rh_wall+1]))


class Maze:
    def __init__(self, arr, robot_current=None, path=[]):
        self.arr = arr
        self.path = path[:]
        if robot_current is None:
            self.robot_current = np.array(np.where(self.arr=='@')).squeeze()
        else:
            self.robot_current = robot_current
        if self.path ==[]:
            self.path.append(tuple(self.robot_current))

        self.shelter_ij = np.array(np.where(self.arr=='S')).squeeze()


    def next_mazes(self):

        next_mazes = []

        for d in DIRECTIONS:
            neighbour_ij = self.robot_current + DIRECTIONS[d]
            neighbour = self.arr[neighbour_ij[0], neighbour_ij[1]]
            # print(self.arr[neighbour_ij[0], neighbour_ij[1]])
            if neighbour=='#':
                continue
            elif neighbour=='.' and tuple(neighbour_ij) not in self.path:
                new_path = self.path + [ (tuple(neighbour_ij))]
                next_mazes.append(Maze(self.arr, neighbour_ij, new_path ))

            elif neighbour =='S':

                new_path = self.path #+ [ (tuple(neighbour_ij))]
                return len(new_path)


        return next_mazes


    def __str__(self):
        parr = np.copy(self.arr)
        parr[:] = self.arr[:]
        for ij in self.path:
            parr[ij[0], ij[1]] = 'X'

        parr[self.robot_current[0], self.robot_current[1]] = 'O'
        s = ''
        for row in parr:
            s +=f' {"".join(row)}\n'
        return s









def load(path ='./input.prod'):
    with open(path) as f:
        regions_s = f.read().split('\n\n')[:]



    rs = []
    for s in regions_s[:-1]:
        rs.append(Region(s))
    rs.append(Region(regions_s[-1][:-1]))

    return rs


def solve_maze(m):

    proc_queue = [m]


    count = 0

    lowest = m.arr.size
    while len(proc_queue)>0:

        this_maze = proc_queue.pop(0)
        # print(100*'\n')
        print(this_maze)


        next_mazes = this_maze.next_mazes()


        if type(next_mazes)==list:
            while len(next_mazes) ==1:
                next_mazes = next_mazes[0].next_mazes()
                if type(next_mazes)==int:
                    break

        if type(next_mazes)==int:
            print(f'Found path to shelter! It is {next_mazes} steps.')
            if lowest > next_mazes:
                print(f'\tNew lowest path!')
                lowest=next_mazes


        elif type(next_mazes)==list:
            proc_queue.extend(next_mazes)

    return lowest







if __name__=='__main__':


    # s ='''#################################
# #@......#@..#...#@......#@......#
# #.#####.#.#.#.#.#.#######.#######
# #...#.#.#.#...#.#.#.....#...#...#
# ###.#.#.#.#.###.#.#.###.#.#.###.#
# #...#.#.#.#.#.#.#.#.#.#.#.#...#.#
# #.###.#.#.###.#.#.###.#.#.###.#.#
# #...#..S#.....#S#......S#...#..S#
# #################################'''



    regions = load('./input.prod')
    print(regions)


    region_sols  =[]
    count = 1
    for region in regions:
        maze_sols = []
        region_count =0
        for maze in region.mazes:
            maze_sols.append(solve_maze(maze))
            region_count+= solve_maze(maze)



        count *=region_count
        region_sols.append(maze_sols)

    print(region_sols)

    print(count)










