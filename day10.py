import copy
import math
from z3 import Solver, Int, solve, Optimize, simplify, Real

TEST = 0
import collections

path = "inputs/day10/real.txt"
if TEST:
    path = path.replace("real", "test")

file = open(path)

grids = []
current_grid = []
for line in file:
    line = line.strip()
    if not line:
        if current_grid:
            grids.append(current_grid)
        current_grid = []
        continue
    current_grid.append(list(line))

if current_grid:
    grids.append(current_grid)
# print(grids)

def solve_grid_part1(grid):
    n, m = len(grid), len(grid[0])
    def get_bit(point):
        i, j = point
        return grid[i][j]
    def get_neighbors(point):
        i, j = point
        neighbors = []
        for x, y in ((-1, 0), (1, 0), (0, 1), (0, -1)):
            i2, j2 = i + x, j + y
            if i2 < 0 or i2 >= n or j2 < 0 or j2 >= m:
                continue
            neighbors.append((i2, j2))
        return neighbors
    def bfs(i, j):
        cur = [(i, j)]
        visited = set(cur)
        for round in range(1, n * m):
            nx = []
            for point in cur:
                for neighbor in get_neighbors(point):
                    if neighbor not in visited:
                        if get_bit(neighbor) == 'S':
                            return round
                        elif get_bit(neighbor) == '.':
                            nx.append(neighbor)
                            visited.add(neighbor)
            cur = nx
            if not cur:
                 break
            # print(cur)
        return -1

    ret = 0
    for i in range(n):
        for j in range(m):
            if grid[i][j] == '@':
                ret += bfs(i, j)
    return ret


def print_grid(grid):
    [print(''.join(row)) for row in grid]

ret = 1
for grid in grids:
    print_grid(grid)
    moves = solve_grid_part1(grid)
    print(moves)
    ret *= moves
print(ret)
