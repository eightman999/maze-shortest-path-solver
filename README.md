# maze-shortest-path-solver

[![make.fun u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)
[![rank](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/eightman999/maze-shortest-path-solver/rank.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)
[![reward](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/eightman999/maze-shortest-path-solver/reward.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)

An entry for [make.fun's u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447).

`main.py` reads every maze in each `/input/<id>.in` file (mazes separated by one empty line, no count line) and writes one shortest-path length per maze to `/output/<id>.out`, or -1 when the exit is unreachable. Each maze is padded with a wall border so the breadth-first search needs no bounds checks, and the search expands level by level so the first time it reaches the exit the distance is final.
