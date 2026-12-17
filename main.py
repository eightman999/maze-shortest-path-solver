# maze-entry: shortest path from 'S' to 'E' by breadth-first search.
#
# Input contract
#   Reads every "<id>.in" file inside MAKEFUN_INPUT_DIR (default /input).
#   A file contains one or more mazes separated by a single empty line;
#   there is no maze-count header.
# Output contract
#   Writes "<id>.out" inside MAKEFUN_OUTPUT_DIR (default /output) holding
#   one integer per maze, in file order: the number of steps on a
#   shortest S->E path, or -1 when E cannot be reached.
#
# Approach
#   Each maze is copied into a grid of mutable rows surrounded by a
#   one-cell wall border, so every cell's four neighbours are always
#   in range and no bounds checks are needed.  A cell is marked visited
#   by overwriting it with '#', which folds the visited set into the
#   grid itself.  The frontier is a FIFO queue processed level by
#   level, so the first time the exit is dequeued its distance is
#   already the shortest.

import os
from collections import deque


def shortest_path(lines):
    """Return the BFS distance from 'S' to 'E' in the maze, or -1."""
    width = len(lines[0])

    grid = [bytearray(b"#" * (width + 2))]
    start = goal = None
    for r, row in enumerate(lines):
        padded = bytearray(b"#" + row.encode() + b"#")
        for c in range(1, width + 1):
            cell = padded[c]
            if cell == 83:  # 'S'
                start = (r + 1, c)
            elif cell == 69:  # 'E'
                goal = (r + 1, c)
        grid.append(padded)
    grid.append(bytearray(b"#" * (width + 2)))

    queue = deque([start + (0,)])
    grid[start[0]][start[1]] = 35  # wall off the start: visited == '#'

    while queue:
        r, c, dist = queue.popleft()
        dist += 1
        for nr, nc in ((r, c + 1), (r, c - 1), (r + 1, c), (r - 1, c)):
            if (nr, nc) == goal:
                return dist
            if grid[nr][nc] != 35:
                grid[nr][nc] = 35
                queue.append((nr, nc, dist))
    return -1


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)

    for fname in os.listdir(in_dir):
        if not fname.endswith(".in"):
            continue
        with open(os.path.join(in_dir, fname)) as fh:
            text = fh.read()

        answers = []
        for block in text.strip("\n").split("\n\n"):
            rows = block.split("\n")
            if rows[0] == "":
                continue
            answers.append(str(shortest_path(rows)))

        with open(os.path.join(out_dir, fname[:-3] + ".out"), "w") as fh:
            fh.write("\n".join(answers) + "\n")


if __name__ == "__main__":
    main()
