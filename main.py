"""Fastest-maze solver for make.fun's "64-Maze Blitz" bounty.

Reads a batch of mazes and writes the shortest 4-directional step count
from 'S' to 'E' for each, or -1 when unreachable.

File mode (grading): reads the single file in /input and writes the
answers to /output/<same id>.out.  Stdin/stdout mode (the listing's sample
check): when /input holds no file, reads the batch from stdin and prints
the answers to stdout.

Tight BFS: flat grid padded with walls (so no bounds checks), visited
cells marked by overwriting the grid with '#', level-by-level search with
a plain list queue and a head index.  Optimisations over the naive form:

- the goal is detected when a cell is popped from the queue, not once
  per generated neighbour, which drops four integer comparisons per
  visited cell for one comparison per popped cell;
- `queue.append` is bound once to a local name;
- three O(1) early exits per maze, decided from the four neighbours of
  S and E before any search: E adjacent to S answers 1, S boxed in by
  walls answers -1, E boxed in by walls answers -1.

A bidirectional BFS was tried first in this revision session and measured
slower on the practice test (two distance arrays plus a per-neighbour
other-side check cost more than the halved search saves when several
mazes are unreachable or force a single long corridor), so this file
keeps the plain BFS with the optimisation pass above.
Python 3.13, standard library only.
"""

import os
import sys

WALL = 35  # ord('#')
EXIT = 69  # ord('E')


def bfs(grid, width, start, goal):
    """Shortest steps from start to goal on the padded flat grid, or -1."""
    grid[start] = WALL
    queue = [start]
    append = queue.append
    head = 0
    dist = 0
    while head < len(queue):
        level_end = len(queue)
        while head < level_end:
            cur = queue[head]
            head += 1
            if cur == goal:
                return dist
            up = cur - width
            if grid[up] != WALL:
                grid[up] = WALL
                append(up)
            down = cur + width
            if grid[down] != WALL:
                grid[down] = WALL
                append(down)
            left = cur - 1
            if grid[left] != WALL:
                grid[left] = WALL
                append(left)
            right = cur + 1
            if grid[right] != WALL:
                grid[right] = WALL
                append(right)
        dist += 1
    return -1


def solve(data):
    """Solve one batch; data is the whole input as bytes. Returns the
    answer text (one integer per line, trailing newline)."""
    toks = data.split()
    if not toks:
        return ""
    n = len(toks)
    i = 1  # toks[0] is T
    t = int(toks[0])
    out = []
    append = out.append
    for _ in range(t):
        rows = int(toks[i])
        cols = int(toks[i + 1])
        i += 2
        width = cols + 2
        # Flat grid padded with a one-cell wall border.
        grid = bytearray(b"#" * ((rows + 2) * width))
        start = -1
        goal = -1
        for r in range(rows):
            row = toks[i]
            i += 1
            base = (r + 1) * width + 1
            grid[base:base + cols] = row
            j = row.find(b"S")
            if j >= 0:
                start = base + j
            j = row.find(b"E")
            if j >= 0:
                goal = base + j
        if start < 0 or goal < 0:
            append("-1")
        elif (grid[start - width] == EXIT or grid[start + width] == EXIT
                or grid[start - 1] == EXIT or grid[start + 1] == EXIT):
            # E is one step from S.
            append("1")
        elif (grid[start - width] == WALL and grid[start + width] == WALL
                and grid[start - 1] == WALL and grid[start + 1] == WALL):
            # S is boxed in by walls.
            append("-1")
        elif (grid[goal - width] == WALL and grid[goal + width] == WALL
                and grid[goal - 1] == WALL and grid[goal + 1] == WALL):
            # E is boxed in by walls.
            append("-1")
        else:
            append(str(bfs(grid, width, start, goal)))
    return "\n".join(out) + "\n"


def main():
    in_name = None
    try:
        names = os.listdir("/input")
    except OSError:
        names = []
    if names:
        in_name = names[0]
        with open(os.path.join("/input", in_name), "rb") as f:
            data = f.read()
        result = solve(data)
        if in_name.endswith(".in"):
            out_name = in_name[:-3] + ".out"
        else:
            out_name = in_name + ".out"
        os.makedirs("/output", exist_ok=True)
        with open(os.path.join("/output", out_name), "wb") as f:
            f.write(result.encode())
    else:
        data = sys.stdin.buffer.read()
        sys.stdout.write(solve(data))


if __name__ == "__main__":
    main()
