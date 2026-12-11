import os

# Directions: 0=up, 1=right, 2=down, 3=left
DR = [(-1, 0), (0, 1), (1, 0), (0, -1)]
SHAPES = {
    '|': {0, 2}, '-': {1, 3},
    'F': {2, 1}, '7': {2, 3},
    'L': {0, 1}, 'J': {0, 3},
}
COST = {'|': 2, '-': 3, 'F': 5, '7': 7, 'L': 11, 'J': 13}


def solve(grid):
    grid = [row for row in grid if row]
    h, w = len(grid), len(grid[0])

    # Candidate shapes per cell (None for obstructions)
    cand = {}
    for r in range(h):
        for c in range(w):
            ch = grid[r][c]
            if ch == '#':
                continue
            cand[(r, c)] = set(SHAPES) if ch == '.' else {ch}

    def possible(cell, d):
        """Set of booleans: can `cell` connect / not connect in direction d."""
        return {d in SHAPES[s] for s in cand[cell]}

    # Arc consistency: repeatedly prune shapes whose connection in some
    # direction is incompatible with what the neighbour (or wall) allows.
    queue = list(cand)
    in_queue = set(queue)
    while queue:
        cell = queue.pop()
        in_queue.discard(cell)
        r, c = cell
        for d, (dr, dc) in enumerate(DR):
            nb = (r + dr, c + dc)
            if nb in cand:
                allowed = possible(nb, (d + 2) % 4)
            else:
                allowed = {False}  # edge of board or obstruction
            new = {s for s in cand[cell] if (d in SHAPES[s]) in allowed}
            if new != cand[cell]:
                cand[cell] = new
                # Neighbours of this cell may now be prunable
                for ddr, ddc in DR:
                    n2 = (r + ddr, c + ddc)
                    if n2 in cand and n2 not in in_queue:
                        queue.append(n2)
                        in_queue.add(n2)

    total = 0
    out = [list(row) for row in grid]
    for (r, c), s in cand.items():
        if len(s) == 1:
            shape = next(iter(s))
            out[r][c] = shape
            total += COST[shape] * (1 + r + 1000 * c)
    return total, [''.join(row) for row in out]


if __name__ == '__main__':
    script_dir = os.path.dirname(os.path.abspath(__file__))
    input_path = os.path.join(script_dir, 'input.txt')
    with open(input_path) as f:
        lines = [line.strip() for line in f if line.strip()]
    total, board = solve(lines)
    print(total)
