import re
from collections import defaultdict, deque
import numpy as np

AT      = re.compile(r"^(\w+) is at (-?\d+),\s*(-?\d+)$")
OFFSET  = re.compile(r"^(\w+) is ([+-]?\d+),\s*([+-]?\d+) from (\w+)$")
BETWEEN = re.compile(r"^(\w+) is between (\w+) and (\w+)$")

def parse(lines):
    rows = []  # (coeffs {name: coef}, rhs (x, y))
    for raw in lines:
        line = raw.strip()
        if not line or line.startswith("..."):
            continue
        if m := AT.match(line):
            n, x, y = m.groups()
            rows.append(({n: 1}, (float(x), float(y))))
        elif m := OFFSET.match(line):
            y_, dx, dy, x_ = m.groups()
            rows.append(({y_: 1, x_: -1}, (float(dx), float(dy))))
        elif m := BETWEEN.match(line):
            z, a, b = m.groups()
            rows.append(({z: 2, a: -1, b: -1}, (0.0, 0.0)))
        else:
            raise ValueError(f"Unrecognised instruction: {line!r}")
    return rows

def group_of(target, rows):
    """Every point linked to target by any chain of rules."""
    adj = defaultdict(set)
    for coeffs, _ in rows:
        for a in coeffs:
            adj[a].update(coeffs)
    seen, queue = {target}, deque([target])
    while queue:
        for m in adj[queue.popleft()]:
            if m not in seen:
                seen.add(m)
                queue.append(m)
    return seen

def solve_point(target, rows):
    if not any(target in coeffs for coeffs, _ in rows):
        raise ValueError(f"{target} does not appear in any instruction")

    group = group_of(target, rows)
    sub = [r for r in rows if any(n in group for n in r[0])]

    names = {n: i for i, n in enumerate(sorted(group))}
    M = np.zeros((len(sub), len(names)))
    B = np.zeros((len(sub), 2))
    for r, (coeffs, rhs) in enumerate(sub):
        for n, c in coeffs.items():
            M[r, names[n]] = c
        B[r] = rhs

    rank = np.linalg.matrix_rank(M)
    if rank < len(names):
        raise SystemExit(
            f"{target}'s group has {len(names)} points but only rank {rank}: "
            "no 'is at' anchor in this group, so its absolute position is undetermined."
        )

    P, *_ = np.linalg.lstsq(M, B, rcond=None)
    x, y = P[names[target]]
    return x, y, len(names), len(sub)

with open("input.prod") as f:
    rows = parse(f)

x, y, n_pts, n_rules = solve_point("X", rows)
print(f"X = ({x:.2f}, {y:.2f})  [group: {n_pts} points, {n_rules} rules]")
