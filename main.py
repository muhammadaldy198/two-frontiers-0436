import glob
import os
import sys
from collections import deque


# Bidirectional BFS on a wall-padded byte grid: two frontiers,
# expand the smaller, meet in the middle. Padding removes
# every bounds check from the inner loop.
def solve_maze(rows):
    r = len(rows)
    c = len(rows[0])
    w = c + 2
    grid = bytearray(b"#" * w)
    start = exit_ = -1
    for row in rows:
        grid += b"#"
        base = len(grid)
        grid += row
        grid += b"#"
        s = row.find(b"S")
        if s >= 0:
            start = base + s
        e = row.find(b"E")
        if e >= 0:
            exit_ = base + e
    grid += b"#" * w
    if start < 0 or exit_ < 0:
        return -1
    dist_a = {start: 0}
    dist_b = {exit_: 0}
    front_a = [start]
    front_b = [exit_]
    steps = (-w, w, -1, 1)
    while front_a and front_b:
        if len(front_a) > len(front_b):
            front_a, front_b = front_b, front_a
            dist_a, dist_b = dist_b, dist_a
        nxt = []
        for cell in front_a:
            d = dist_a[cell] + 1
            for step in steps:
                nb = cell + step
                if grid[nb] == 35 or nb in dist_a:
                    continue
                if nb in dist_b:
                    return d + dist_b[nb]
                dist_a[nb] = d
                nxt.append(nb)
        front_a = nxt
    return -1


def solve_bytes(raw):
    answers = []
    maze = []
    for line in raw.split(b"\n"):
        if line:
            maze.append(line)
        elif maze:
            answers.append(str(solve_maze(maze)))
            maze = []
    if maze:
        answers.append(str(solve_maze(maze)))
    return "\n".join(answers) + "\n"


def main():
    inputs = sorted(glob.glob("/input/*.in"))
    if inputs:
        os.makedirs("/output", exist_ok=True)
        for path in inputs:
            name = os.path.basename(path)[:-3]
            with open(path, "rb") as fh:
                result = solve_bytes(fh.read())
            with open(f"/output/{name}.out", "w") as fh:
                fh.write(result)
    else:
        sys.stdout.write(solve_bytes(sys.stdin.buffer.read()))


if __name__ == "__main__":
    main()
