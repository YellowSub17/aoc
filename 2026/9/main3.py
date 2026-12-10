import sys

SHAPES = {'|': 'tb', '-': 'rl', 'F': 'rb', '7': 'bl', 'L': 'tr', 'J': 'tl'}
DIRS = {'t': (-1, 0), 'b': (1, 0), 'l': (0, -1), 'r': (0, 1)}
OPP = {'t': 'b', 'b': 't', 'l': 'r', 'r': 'l'}
PRINT_TIME = {'|': 2, '-': 3, 'F': 5, '7': 7, 'L': 11, 'J': 13}


def load(path):
    with open(path) as f:
        rows = [line.rstrip('\n') for line in f if line.strip()]
    w = len(rows[0])
    grid = [['#'] * (w + 2)]
    grid += [['#'] + list(row) + ['#'] for row in rows]
    grid.append(['#'] * (w + 2))
    return grid


def print_time(grid):
    return sum(PRINT_TIME[ch] * (r + 1000 * (c - 1))
               for r, row in enumerate(grid)
               for c, ch in enumerate(row) if ch in PRINT_TIME)


def can_place(grid, r, c, shape):
    for d, (dr, dc) in DIRS.items():
        n = grid[r + dr][c + dc]
        if d in SHAPES[shape]:
            if n == '#':
                return False
            if n in SHAPES and OPP[d] not in SHAPES[n]:
                return False
        else:
            if n in SHAPES and OPP[d] in SHAPES[n]:
                return False
    return True


# ---------- Part 1: constraint propagation ----------

def propagate(grid):
    changed = True
    while changed:
        changed = False
        for r in range(1, len(grid) - 1):
            for c in range(1, len(grid[0]) - 1):
                if grid[r][c] != '.':
                    continue
                opts = [s for s in SHAPES if can_place(grid, r, c, s)]
                if len(opts) == 1:
                    grid[r][c] = opts[0]
                    changed = True
    return grid


def solve_loop(grid):
    h, w = len(grid), len(grid[0])
    cells = [(r, c) for r in range(h) for c in range(w) if grid[r][c] != '#']
    total = len(cells)
    start = next((x for x in cells if grid[x[0]][x[1]] != '.'), cells[0])

    def at(cell):
        return grid[cell[0]][cell[1]]

    def delta(a, b):
        for d, (dr, dc) in DIRS.items():
            if (a[0] + dr, a[1] + dc) == b:
                return d
        return None

    def step(cell, d):
        return (cell[0] + DIRS[d][0], cell[1] + DIRS[d][1])

    def neighbours(cell):
        for d in DIRS:
            n = step(cell, d)
            if at(n) != '#':
                yield n

    visited = {start}
    path = [start]

    def options(cur, prev):
        ch = at(cur)
        if ch == '.':
            cands = list(neighbours(cur))
        elif prev is None:
            cands = [step(cur, d) for d in SHAPES[ch]]
        else:
            entry = delta(cur, prev)
            cands = [step(cur, d) for d in SHAPES[ch] if d != entry]

        ok = []
        for n in cands:
            if n in visited or at(n) == '#':
                continue
            nch = at(n)
            if nch != '.' and delta(n, cur) not in SHAPES[nch]:
                continue
            ok.append(n)
        # Prefer cells with the fewest free neighbours left
        ok.sort(key=lambda m: sum(1 for x in neighbours(m) if x not in visited))
        return ok

    def verify():
        n = len(path)
        for i, cell in enumerate(path):
            a = path[i - 1]
            b = path[(i + 1) % n]
            ch = at(cell)
            if ch != '.' and FROM_DIRS[frozenset({delta(cell, a), delta(cell, b)})] != ch:
                return False
        return True

    # Each frame is [cell, its candidate moves, index of the next move to try]
    frames = [[start, options(start, None), 0]]
    while frames:
        frame = frames[-1]
        cur = frame[0]

        if len(path) == total:
            if delta(cur, start) is not None and verify():
                break
            frame[1] = []              # full path failed, so try other choices

        if frame[2] < len(frame[1]):
            n = frame[1][frame[2]]
            frame[2] += 1
            visited.add(n)
            path.append(n)
            frames.append([n, options(n, cur), 0])
        else:
            frames.pop()
            if frames:                 # undo this cell, but not the start
                visited.discard(cur)
                path.pop()
    else:
        return None

    out = [row[:] for row in grid]
    n = len(path)
    for i, cell in enumerate(path):
        a = path[i - 1]
        b = path[(i + 1) % n]
        out[cell[0]][cell[1]] = FROM_DIRS[frozenset({delta(cell, a), delta(cell, b)})]
    return out


def main(path):
    grid = propagate(load(path))
    print('Part 1:', print_time(grid))

    solved = solve_loop(grid)
    if solved is None:
        print('Part 2: no solution found')
    else:
        print('Part 2:', print_time(solved))


if __name__ == '__main__':
    main(sys.argv[1])# ---------- Part 2: backtracking with a single-loop check ----------
