

SHAPES = {'|': 'tb', '-': 'rl', 'F': 'rb', '7': 'bl', 'L': 'tr', 'J': 'tl'}
DIRS = {'t': (-1, 0), 'b': (1, 0), 'l': (0, -1), 'r': (0, 1)}
OPP = {'t': 'b', 'b': 't', 'l': 'r', 'r': 'l'}
PRINT_TIME = {'|': 2, '-': 3, 'F': 5, '7': 7, 'L': 11, 'J': 13}


def can_place(grid, r, c, shape):
    for d, (dr, dc) in DIRS.items():
        n = grid[r + dr][c + dc]
        if d in SHAPES[shape]:
            # Must connect to a trace that connects back (or to an unknown cell)
            if n == '#':
                return False
            if n in SHAPES and OPP[d] not in SHAPES[n]:
                return False
        else:
            # Must not connect to a neighbour that points at us
            if n in SHAPES and OPP[d] in SHAPES[n]:
                return False
    return True


def is_single_loop(grid):
    cells = [(r, c) for r, row in enumerate(grid)
             for c, ch in enumerate(row) if ch in SHAPES]
    if not cells:
        return False
    sr, sc = cells[0]
    r, c = sr, sc
    exit_side = SHAPES[grid[r][c]][0]
    steps = 0
    while True:
        dr, dc = DIRS[exit_side]
        r, c = r + dr, c + dc
        steps += 1
        if (r, c) == (sr, sc):
            break
        if steps > len(cells):          # safety: should never happen on valid grids
            return False
        entry = OPP[exit_side]
        exit_side = next(d for d in SHAPES[grid[r][c]] if d != entry)
    return steps == len(cells)


def solve(grid, dots):
    def rec(i):
        if i == len(dots):
            return is_single_loop(grid)
        r, c = dots[i]
        for shape in SHAPES:
            if can_place(grid, r, c, shape):
                grid[r][c] = shape
                if rec(i + 1):
                    return True
                grid[r][c] = '.'
        return False
    return rec(0)


def print_time(grid):
    return sum(PRINT_TIME[ch] * (r + 1000 * (c - 1))
               for r, row in enumerate(grid)
               for c, ch in enumerate(row) if ch in PRINT_TIME)


def load(path):
    with open(path) as f:
        rows = [line.rstrip('\n') for line in f if line.strip()]
    w = len(rows[0])
    grid = [['#'] * (w + 2)]
    grid += [['#'] + list(row) + ['#'] for row in rows]
    grid.append(['#'] * (w + 2))
    return grid


if __name__ == '__main__':
    import sys
    from main import Grid           # main.py must be guarded, see above
    sys.setrecursionlimit(1_000_000)

    with open(sys.argv[1]) as f:
        rows = [line.rstrip('\n') for line in f if line.strip()]

    g = Grid(contents=rows, bounds=True)
    g.solve()                        # Part 1 propagation

    grid = [list(row) for row in g.contents]     # solve() needs mutable rows
    dots = [(r, c) for r, row in enumerate(grid)
            for c, ch in enumerate(row) if ch == '.']
    print('unknown cells:', len(dots))

    if solve(grid, dots):
        print(print_time(grid))
    else:
        print('no solution found')
