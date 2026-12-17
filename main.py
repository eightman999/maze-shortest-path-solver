# Shortest maze path via breadth-first search.
# Each maze is padded with a one-cell wall border so neighbor
# lookups never need bounds checks. BFS expands level by level
# from the start; the level at which the exit is first reached
# is the answer, or -1 if the queue empties without reaching it.
# Mazes in one file are separated by a single empty line and
# are answered in file order.

import os
from collections import deque

def solve_maze(lines):
    h = len(lines); w = len(lines[0]); pw = w + 2
    rows = ["#" * pw]
    for ln in lines:
        rows.append("#" + ln + "#")
    rows.append("#" * pw)
    flat = "".join(rows).encode()
    s = flat.index(83); e = flat.index(69)
    vis = bytearray(len(flat)); vis[s] = 1
    dq = deque([s]); dist = 0
    while dq:
        dist += 1
        for _ in range(len(dq)):
            cur = dq.popleft()
            for nb in (cur + 1, cur - 1, cur + pw, cur - pw):
                if nb == e: return dist
                if not vis[nb] and flat[nb] != 35: vis[nb] = 1; dq.append(nb)
    return -1

def main():
    ind = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    outd = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(outd, exist_ok=True)
    for name in os.listdir(ind):
        if not name.endswith(".in"):
            continue
        text = open(os.path.join(ind, name)).read()
        mazes = [block.split("\n") for block in text.strip("\n").split("\n\n")]
        ans = [str(solve_maze(m)) for m in mazes if m and m[0] != ""]
        open(os.path.join(outd, name[:-3] + ".out"), "w").write("\n".join(ans) + "\n")

if __name__ == "__main__":
    main()
