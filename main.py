"""Fastest-maze solver for make.fun's "64-Maze Blitz" bounty.

Reads a batch of mazes and writes the shortest 4-directional step count
from 'S' to 'E' for each, or -1 when unreachable.

File mode (grading): reads the single file in /input and writes the
answers to /output/<same id>.out.  Stdin/stdout mode (the listing's sample
check): when /input holds no file, reads the batch from stdin and prints
the answers to stdout.

Tight BFS: flat grid padded with walls (so no bounds checks), visited
cells marked by overwriting the grid with '#', level-by-level search with
a plain list queue and a head index.  Python 3.13, standard library only.
"""

import os
import sys

WALL = 35  # ord('#')


def bfs(grid, width, start, goal):
    """Shortest steps from start to goal on the padded flat grid, or -1."""
    grid[start] = WALL
    queue = [start]
    head = 0
    dist = 0
    while head < len(queue):
        dist += 1
        level_end = len(queue)
        while head < level_end:
            cur = queue[head]
            head += 1
            up = cur - width
            if grid[up] != WALL:
                if up == goal:
                    return dist
                grid[up] = WALL
                queue.append(up)
            down = cur + width
            if grid[down] != WALL:
                if down == goal:
                    return dist
                grid[down] = WALL
                queue.append(down)
            left = cur - 1
            if grid[left] != WALL:
                if left == goal:
                    return dist
                grid[left] = WALL
                queue.append(left)
            right = cur + 1
            if grid[right] != WALL:
                if right == goal:
                    return dist
                grid[right] = WALL
                queue.append(right)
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
