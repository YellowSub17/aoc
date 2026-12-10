import sys
import time
from collections import deque

SHAPES = {'|': 'tb', '-': 'rl', 'F': 'rb', '7': 'bl', 'L': 'tr', 'J': 'tl'}
DIRS = {'t': (-1, 0), 'b': (1, 0), 'l': (0, -1), 'r': (0, 1)}
OPP = {'t': 'b', 'b': 't', 'l': 'r', 'r': 'l'}
PRINT_TIME = {'|': 2, '-': 3, 'F': 5, '7': 7, 'L': 11, 'J': 13}
FROM_DIRS = {frozenset(v): k for k, v in SHAPES.items()}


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


# ---------- Part 1: propagation ----------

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


# ---------- Probing: try each shape, keep only the ones that survive ----------

def chain_closes(grid, r, c, total):
    """True if the shape at (r, c) closes a loop that doesn't cover every trace."""
    side = SHAPES[grid[r][c]][0]
    cr, cc, n = r, c, 0
    while True:
        dr, dc = DIRS[side]
        cr, cc = cr + dr, cc + dc
        n += 1
        if (cr, cc) == (r, c):
            return n != total
        ch = grid[cr][cc]
        if ch not in SHAPES:
            return False
        entry = OPP[side]
        side = next(d for d in SHAPES[ch] if d != entry)


def local_propagate(grid, seeds):
    """Fill forced shapes outward from seeds. Returns the cells filled,
    or None (after undoing its changes) if a cell has no valid shape."""
    changed = []
    queue = deque(seeds)
    while queue:
        r, c = queue.popleft()
        if grid[r][c] != '.':
            continue
        opts = [s for s in SHAPES if can_place(grid, r, c, s)]
        if not opts:
            for rr, cc in changed:
                grid[rr][cc] = '.'
            return None
        if len(opts) == 1:
            grid[r][c] = opts[0]
            changed.append((r, c))
            for dr, dc in DIRS.values():
                queue.append((r + dr, c + dc))
    return changed


def probe(grid, total):
    """Try every shape for each unknown cell and keep only the ones that survive.
    Returns the updated grid, or None if some cell has no valid shape."""
    h, w = len(grid), len(grid[0])
    progress = True
    while progress:
        progress = False
        for r in range(1, h - 1):
            for c in range(1, w - 1):
                if grid[r][c] != '.':
                    continue
                seeds = [(r + dr, c + dc) for dr, dc in DIRS.values()]
                ok = []
                for s in SHAPES:
                    if not can_place(grid, r, c, s):
                        continue
                    grid[r][c] = s
                    if chain_closes(grid, r, c, total):
                        grid[r][c] = '.'
                        continue
                    changed = local_propagate(grid, seeds)
                    grid[r][c] = '.'
                    if changed is None:
                        continue
                    for rr, cc in changed:          # undo the hypothetical fills
                        grid[rr][cc] = '.'
                    ok.append(s)
                if len(ok) == 1:
                    grid[r][c] = ok[0]
                    local_propagate(grid, seeds)    # commit the deduction
                    progress = True
                elif not ok:
                    return None
    return grid


# ---------- Part 2: walk the loop, saving only decision points ----------

def solve_loop(grid):
    h, w = len(grid), len(grid[0])
    orig = [row[:] for row in grid]
    cells = [(r, c) for r in range(h) for c in range(w) if grid[r][c] != '#']
    total = len(cells)
    start = next(x for x in cells if grid[x[0]][x[1]] != '.')

    def at(cell):
        return grid[cell[0]][cell[1]]

    def step(cell, d):
        return (cell[0] + DIRS[d][0], cell[1] + DIRS[d][1])

    def delta(a, b):
        for d in DIRS:
            if step(a, d) == b:
                return d
        return None

    def set_shape(cell, prev, nxt):
        if at(cell) == '.':
            grid[cell[0]][cell[1]] = FROM_DIRS[frozenset({delta(cell, prev), delta(cell, nxt)})]

    def restore(cell):
        grid[cell[0]][cell[1]] = orig[cell[0]][cell[1]]

    def connected_remainder(nxt):
        """True if every unvisited cell is reachable from nxt through unvisited cells."""
        need = total - len(visited)
        seen = set()
        stack = [nxt]
        while stack:
            cur = stack.pop()
            for d in DIRS:
                n = step(cur, d)
                if at(n) != '#' and n not in visited and n not in seen:
                    seen.add(n)
                    stack.append(n)
        return len(seen) == need

    visited = {start}
    path = [start]
    decisions = []   # each: [index of the decision cell in path, candidate exits, index in use]

    def exits(cur, prev):
        """Valid next cells from cur, having arrived from prev."""
        ch = at(cur)
        if prev is None:                       # the start cell: use its own shape
            dirs = list(SHAPES[ch])
        elif ch == '.':                        # unknown cell: any direction
            dirs = list(DIRS)
        else:                                  # known cell: the exit that isn't the entry
            dirs = [d for d in SHAPES[ch] if d != delta(cur, prev)]

        result = []
        for d in dirs:
            n = step(cur, d)
            nch = at(n)
            if nch == '#':
                continue
            if n == start:
                if len(path) != total:        # can only close once every cell is used
                    continue
            elif n in visited:
                continue
            if nch != '.' and delta(n, cur) not in SHAPES[nch]:
                continue
            result.append(n)
        return result

    def backtrack():
        while decisions:
            idx, cands, k = decisions[-1]
            # Undo everything after the decision cell
            while len(path) > idx + 1:
                c = path.pop()
                visited.discard(c)
                restore(c)
            cur, prev = path[idx], path[idx - 1]
            restore(cur)
            k += 1
            if k < len(cands):
                decisions[-1][2] = k
                nxt = cands[k]
                set_shape(cur, prev, nxt)
                if nxt == start:
                    return 'done'
                visited.add(nxt)
                path.append(nxt)
                return 'moved'
            decisions.pop()                    # no options left here, go further back
        return 'fail'

    first = exits(start, None)
    if not first:
        return None
    visited.add(first[0])
    path.append(first[0])

    t0 = time.time()
    last_print = t0
    iterations = 0
    deepest = 0

    while True:
        iterations += 1
        deepest = max(deepest, len(path))

        now = time.time()
        if now - last_print >= 5:
            last_print = now
            print(f'iter={iterations:,}  path={len(path)}/{total}  '
                  f'deepest={deepest}/{total}  decisions={len(decisions)}  '
                  f'elapsed={now - t0:.0f}s', flush=True)

        cur, prev = path[-1], path[-2]
        cands = exits(cur, prev)
        if len(cands) > 1:
            good = []
            for n in cands:
                if n == start:
                    good.append(n)
                    continue
                visited.add(n)
                if connected_remainder(n):
                    good.append(n)
                visited.discard(n)
            cands = good
        if len(cands) > 1:
            decisions.append([len(path) - 1, cands, 0])

        if cands:
            nxt = cands[0]
            set_shape(cur, prev, nxt)
            if nxt == start:
                return grid
            visited.add(nxt)
            path.append(nxt)
        else:
            outcome = backtrack()
            if outcome == 'done':
                return grid
            if outcome == 'fail':
                return None


def main(path_arg):
    grid = propagate(load(path_arg))
    print('Part 1:', print_time(grid))

    total = sum(ch != '#' for row in grid for ch in row)
    grid = probe(grid, total)
    if grid is None:
        print('Part 2: no solution found')
        return
    print('unknown after probing:', sum(ch == '.' for row in grid for ch in row), flush=True)

    solved = solve_loop(grid)
    if solved is None:
        print('Part 2: no solution found')
    else:
        print('Part 2:', print_time(solved))


if __name__ == '__main__':
    main(sys.argv[1])
