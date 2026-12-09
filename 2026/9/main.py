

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





# print(f'{trace_connections=}')
# print(f'{trace_anticonnections=}')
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

    def __init__(self, contents):
        self.original_contents = contents[:]
        self.contents = contents[:]

        self.n_rows = len(self.contents)
        self.n_cols = len(self.contents[0])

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
            print(f'{count=}')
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
 #        print()
        # print(f'{i=},{j=}')
        # print(f' {top}')
        # print(f'{left}{self.contents[i][j]}{right}')
        # print(f' {bottom}')
        # print()

        connections = self.get_connections(i,j)
        blocks = self.get_blocks(i,j)
        # print(f'{connections=}, {blocks=}')


        candidates = possible_traces
        for block in blocks:
            candidates = candidates.intersection(anticonnections_trace[block])

        # print(f'{candidates=} (after blocks)')

        for connection in connections:
            candidates = candidates.intersection(connections_trace[connection])

        # print(f'{candidates=} (after connections)')

        return candidates




    def get_connections(self, i, j):
        top = self.contents[i-1][j]
        right = self.contents[i][j+1]
        bottom = self.contents[i+1][j]
        left = self.contents[i][j-1]

        connections = set()
        if top in connections_trace['b']:
            # print(f"top in connections_trace['b']")
            connections.add('t')
        if right in connections_trace['l']:
            # print(f"right in connections_trace['l']")
            connections.add('r')

        if bottom in connections_trace['t']:
            # print(f"bottom in connections_trace['t']")
            connections.add('b')

        if left in connections_trace['r']:
            # print(f"left in connections_trace['r']")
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















with open('./input.test') as f:
    contents = f.read().split('\n')[:-1]



# contents = ['F-7', '|#|', 'L-J']



g = Grid(contents)
for row in g.contents:
    print(row)


g.solve()
for row in g.contents:
    print(row)



print(g.calc_print_time())



# print('')
# print('xxxxxxx')
# print('')


# print(g.get_neighbors(1,1))





def part1():
    pass

def part2():
    pass







