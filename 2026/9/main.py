

import numpy as np



#F-7
#|#|
#L-J

possible_connections = set('trbl')
possible_traces = set('|-F7LJ')



##this peice: has these connections
trace_connections = {
        '|': set('tb'),
        '-': set('rl'),
        'F': set('rb'),
        '7': set('bl'),
        'L': set('tr'),
        'J': set('tl'),
        }


trace_anticonnections = {}
for trace in possible_traces:
    # trace_anticonnections[trace] = trace_connections[trace].difference(possible_connections)
    trace_anticonnections[trace] = possible_connections - trace_connections[trace]



connections_trace = {}
for c in possible_connections:
    connections_trace[c] = set()
    for trace in trace_connections:
        if c in trace_connections[trace]:
            connections_trace[c].add(trace)



anticonnections_trace = {}
for c in possible_connections:
    anticonnections_trace[c] = possible_traces - connections_trace[c]

# blockerpos_trace = {}
# for trace in possible_traces:
    # blockerpos_trace[trace]





print(f'{trace_connections=}')
print(f'{trace_anticonnections=}')
print(f'{connections_trace=}')
print(f'{anticonnections_trace=}')




print_times = {
        '|':2,
        '-':3,
        'F':5,
        '7':7,
        'L':11,
        'J':13,
        }



class Grid:

    def __init__(self, contents, i=1, j=1, bounds=False, visited_ij = [], dont_go=''):
        self.dont_go = dont_go
        self.i = i
        self.j = j
        self.original_contents = contents[:]
        self.contents = contents[:]

        self.n_rows = len(self.contents)
        self.n_cols = len(self.contents[0])
        self.visited_ij = visited_ij


        if bounds:
            self.contents.insert(0, '#'*(self.n_cols+2))
            self.contents.append('#'*(self.n_cols+2))
            for i_row in range(1, self.n_rows+1):
                row = self.contents[i_row]
                self.contents[i_row]= f'#{row}#'



    def calc_print_time(self):
        print_time= 0
        for i_row, row in enumerate(self.contents):
            for i_col, char in enumerate(row):

                if char=='.' or char=='#':
                    continue
                else:
                    position_factor = i_row + 1000*(i_col-1)
                    print_time += position_factor*print_times[char]

        return print_time





    def solve(self):

        count = 0

        while True:
            count+=1
            check_change = self.contents[:]
            for i_row in range(1, self.n_rows+1):
                for i_col in range(1, self.n_cols+1):

                    candidates = self.determine_trace(i_row, i_col)

                    if len(candidates)>1:
                        continue
                    elif len(candidates) ==0:
                        continue
                    else:
                        new_row = list(self.contents[i_row])
                        new_row[i_col] = list(candidates)[0]

                        self.contents[i_row] = ''.join(new_row)



            if check_change ==self.contents[:]:
                break











    def determine_trace(self, i, j):

        if self.contents[i][j] !='.':
            return set(self.contents[i][j])

        top = self.contents[i-1][j]
        right = self.contents[i][j+1]
        bottom = self.contents[i+1][j]
        left = self.contents[i][j-1]


        connections = self.get_connections(i,j)
        blocks = self.get_blocks(i,j)


        candidates = possible_traces
        for block in blocks:
            candidates = candidates.intersection(anticonnections_trace[block])


        for connection in connections:
            candidates = candidates.intersection(connections_trace[connection])


        return candidates




    def get_connections(self, i, j):
        top = self.contents[i-1][j]
        right = self.contents[i][j+1]
        bottom = self.contents[i+1][j]
        left = self.contents[i][j-1]

        connections = set()
        if top in connections_trace['b']:
            connections.add('t')
        if right in connections_trace['l']:
            connections.add('r')

        if bottom in connections_trace['t']:
            connections.add('b')

        if left in connections_trace['r']:
            connections.add('l')

        return connections



    def get_blocks(self, i, j):

        top = self.contents[i-1][j]
        right = self.contents[i][j+1]
        bottom = self.contents[i+1][j]
        left = self.contents[i][j-1]



        blocks = set()
        if top in anticonnections_trace['b'] or top=='#':
            blocks.add('t')
        if right in anticonnections_trace['l'] or right=='#':
            blocks.add('r')

        if bottom in anticonnections_trace['t'] or bottom=='#':
            blocks.add('b')

        if left in anticonnections_trace['r'] or left=='#':
            blocks.add('l')

        return blocks


    def get_opens(self, i, j):
        top = self.contents[i-1][j]
        right = self.contents[i][j+1]
        bottom = self.contents[i+1][j]
        left = self.contents[i][j-1]

        opens = set()
        if top=='.':
            opens.add('t')
        if right =='.':
            opens.add('r')
        if bottom=='.':
            opens.add('b')
        if left=='.':
            opens.add('l')
        return opens


    def can_go_dir(self, i, j):
        candidates = set()

        for trace in self.determine_trace(i, j):
            candidates= candidates.union(trace_connections[trace])
        if self.dont_go != '' and self.dont_go in candidates:
            candidates.remove(self.dont_go)
        return candidates






    def next_grids(self):

        grids = []

        if (self.i, self.j) in self.visited_ij:
            return grids

        #if we know the current trace for certain
        if len(self.determine_trace(self.i, self.j))==1:

            if self.contents[self.i][self.j] == '.':
                this_trace = list(self.determine_trace(self.i, self.j))[0]

                new_row = list(self.contents[self.i])
                new_row[self.j] = this_trace
                new_contents = self.contents[:]
                new_contents[self.i] = ''.join(new_row)


                grids.append(Grid(contents=new_contents, i = self.i, j = self.j))

            else:

                next_dirs = self.can_go_dir(self.i, self.j)

                visited_ij = self.visited_ij + [(self.i, self.j)]

                if 'r' in next_dirs:
                    grids.append(Grid(self.contents, i=self.i, j=self.j+1,  dont_go='l', visited_ij=visited_ij))
                if 'b' in next_dirs:
                    grids.append(Grid(self.contents, i=self.i+1, j=self.j,  dont_go='t',visited_ij = visited_ij))
                if 'l' in next_dirs:
                    grids.append(Grid(self.contents, i=self.i, j=self.j-1,  dont_go='r', visited_ij=visited_ij))
                if 't' in next_dirs:
                    grids.append(Grid(self.contents, i=self.i-1, j=self.j,  dont_go='b', visited_ij=visited_ij))




        if len(self.determine_trace(self.i, self.j))>1:

            for this_trace in self.determine_trace(self.i, self.j):

                new_row = list(self.contents[self.i])
                new_row[self.j] = this_trace
                new_contents = self.contents[:]
                new_contents[self.i] = ''.join(new_row)

                grids.append( Grid(contents = new_contents, i=self.i, j=self.j, dont_go=self.dont_go ))

        return grids




































    # def next_grids(self,):


        # if (self.i, self.j) in self.visited_ij:
            # return []

        # #if the current position is known
        # print('@@', self.determine_trace(self.i, self.j))
        # if len(self.determine_trace(self.i, self.j))==1:
            # next_dirs = self.get_connections(self.i, self.j).union(self.get_opens(self.i, self.j))
            # next_dirs = next_dirs.intersection(trace_connections[list(self.determine_trace(self.i, self.j))[0]])

            # for possible_trace in self.determine_trace(self.i, self.j):
                # # print(f'Possible Trace: {possible_trace}')
                # new_row = list(self.contents[self.i])
                # new_row[self.j] = possible_trace
                # self.contents[self.i] = ''.join(new_row)




            # print('xx', next_dirs)

            # new_visited_ij = self.visited_ij + [ (self.i, self.j)]

            # if 'r' in next_dirs:
                # return [Grid(self.contents, i=self.i, j=self.j+1, visited_ij=new_visited_ij, dont_go='l')]
            # elif 'b' in next_dirs:
                # return [Grid(self.contents, i=self.i+1, j=self.j, visited_ij=new_visited_ij, dont_go='t')]
            # elif 'l' in next_dirs:
                # return [Grid(self.contents, i=self.i, j=self.j-1, visited_ij=new_visited_ij, dont_go='r')]
            # elif 't' in next_dirs:
                # return [Grid(self.contents, i=self.i-1, j=self.j, visited_ij=new_visited_ij, dont_go='b')]
            # else:
                # return []

        # elif len(self.determine_trace(self.i, self.j))>1:

            # next_grids = []
            # for possible_trace in self.determine_trace(self.i, self.j):
                # print(f'Possible Trace: {possible_trace}')
                # new_row = list(self.contents[self.i])
                # new_row[self.j] = possible_trace
                # new_contents = self.contents[:]
                # new_contents[self.i] = ''.join(new_row)

                # new_visited_ij = self.visited_ij[:]
                # next_grids.append( Grid(contents=new_contents, i=self.i, j=self.j, visited_ij=new_visited_ij))

            # return next_grids



    def show_grid(self):
        print(f'Current trace: {self.determine_trace(self.i, self.j)}, {self.i=}, {self.j=}')
        print(f'Current options: {self.can_go_dir(self.i, self.j)}')
        print(' '*(self.j+2)+'v')
        for i, row in enumerate(self.contents):
            if i==self.i:
                print(f'> {row}')
            else:
                print(f'  {row}')


    def check_valid_grid(self):

        for i, row in enumerate(self.contents):
            for j, char in enumerate(row):
                if char!='.':
                    continue
                else:
                    next_dirs = self.can_go_dir(i, j)
                    if len(next_dirs) ==0:
                        return False


        return True





if __name__=='__main__':



    with open('./input.prod') as f:
        contents = f.read().split('\n')[:-1]



    def part1():
        g = Grid(contents, bounds=True)
        g.solve()
        print(g.calc_print_time())

    part1()






    # print(g0.check_valid_grid())
    # print(g0.can_go_dir(3,1))




    # for g1 in g0.next_grids():
        # g1.show_grid()

    # # grid0.i = 3
    # # grid0.j = 2
    # # grid0.show_grid()



    g0 = Grid(contents, bounds=True)
    g0.solve()
    g0.i=1
    g0.j=2

    proc_queue = [g0]

    count =0
    import time
    memo = {}
    while len(proc_queue)>0:
        count+=1

        g = proc_queue.pop(0)
        # g.show_grid()


        if g in memo:
            next_grids = memo[g]
        else:
            next_grids = g.next_grids()
            memo[g] = next_grids

        if g.check_valid_grid():
            proc_queue = g.next_grids() + proc_queue



        # proc_queue.extend(g.next_grids())
        # time.sleep(0.0125)
        if count%1000==0:

            print('\n'*120)
            print('COUNT: ', count)
            g.show_grid()

        # if count>400000:
            # break












    # g1 = grid0.next_grids()[0]
    # print(g1.i, g1.j)

    # g2 = g1.next_grids()[0]
    # print(g2.i, g2.j)

    # g3 = g2.next_grids()[0]
    # print(g3.i, g3.j)

    # g4s = g3.next_grids()

    # g40 = g4s[0]
    # g41 = g4s[1]


























