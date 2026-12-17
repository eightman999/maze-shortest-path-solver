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
#   Each maze is flattened into a bytearray framed by a one-cell wall
#   border, so the four neighbours of any cell are always in range and
#   no bounds checks are needed.  Visited cells are walled off in place
#   (written as '#'), which folds the visited set into the grid itself.
#   The frontier is expanded level by level, so the level at which the
#   exit first appears is already the shortest distance.

import os


def shortest_path(lines):
    """Return the BFS distance from 'S' to 'E' in the maze, or -1."""
    stride = len(lines[0]) + 2
    border = "#" * stride
    grid = bytearray(
        (border + "".join("#" + row + "#" for row in lines) + border).encode()
    )
    start = grid.index(83)  # 'S'
    goal = grid.index(69)   # 'E'
    grid[start] = 35        # wall off the start: visited == '#'

    frontier = [start]
    steps = 0
    while frontier:
        steps += 1
        nxt = []
        push = nxt.append
        for cur in frontier:
            nb = cur + 1
            if nb == goal:
                return steps
            if grid[nb] != 35:
                grid[nb] = 35
                push(nb)
            nb = cur - 1
            if nb == goal:
                return steps
            if grid[nb] != 35:
                grid[nb] = 35
                push(nb)
            nb = cur + stride
            if nb == goal:
                return steps
            if grid[nb] != 35:
                grid[nb] = 35
                push(nb)
            nb = cur - stride
            if nb == goal:
                return steps
            if grid[nb] != 35:
                grid[nb] = 35
                push(nb)
        frontier = nxt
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
