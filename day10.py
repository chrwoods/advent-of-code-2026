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

def solve_grid_part2(grid):
    n, m = len(grid), len(grid[0])

    def apply_change(point, dir):
        return (point[0] + dir[0], point[1] + dir[1])
    def is_position_valid(point):
        i, j = point
        if i < 0 or i >= n or j < 0 or j >= m:
            return False
        return grid[i][j] != '#'
    def try_apply_change(point, dir):
        changed = apply_change(point, dir)
        return changed if is_position_valid(changed) else point
    def get_nexts(points):
        nexts = []
        for dir in ((-1, 0), (1, 0), (0, 1), (0, -1)):
            candidate = [try_apply_change(point, dir) for point in points]
            nexts.append(tuple(candidate))
        return nexts

    start_positions = []
    end_positions = []
    for i in range(n):
        for j in range(m):
            if grid[i][j] == '@':
                start_positions.append((i, j))
            elif grid[i][j] == 'S':
                end_positions.append((i, j))



    start = tuple(start_positions)
    end = tuple(end_positions)

    def get_next_round(cur, visited):
        nx = set()
        for points in cur:
            for new_points in get_nexts(points):
                if new_points not in visited:
                    nx.add(new_points)
                    visited.add(new_points)
        return nx

    round = 1
    side_a = {start}
    visited_a = {start}
    side_b = {end}
    visited_b = {end}
    while True:
        side_a = get_next_round(side_a, visited_a)
        if side_a & side_b:
            return round
        round += 1
        # side_b = get_next_round(side_b, visited_b)
        # if side_a & side_b:
        #     return round
        # round += 1

    return -1


def print_grid(grid):
    [print(''.join(row)) for row in grid]

ret = 1
for grid in grids:
    print_grid(grid)
    moves = solve_grid_part2(grid)
    print(moves)
    # break
    ret *= moves
print(ret)
