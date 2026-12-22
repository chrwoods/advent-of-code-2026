import copy
import math
from z3 import Solver, Int, solve, Optimize, simplify, Real

TEST = 0
import collections

path = "inputs/day9/real.txt"
if TEST:
    path = path.replace("real", "test")

file = open(path)

start_grid = []
for line in file.readlines():
    start_grid.append(list(line.strip()))

n = len(start_grid)
m = len(start_grid[0])

def get_spot(grid, i, j):
    if i < 0 or i >= n or j < 0 or j >= m:
        return '#'
    return grid[i][j]

def print_grid(grid):
    [print(''.join(row)) for row in grid]

def print_grid_score(grid):
    ret = 0
    for i in range(n):
        for j in range(m):
            position_factor = 1 + i + j * 1000
            cur = get_spot(grid, i, j)
            mult = 0
            if cur == '|':
                mult = 2
            if cur == '-':
                mult = 3
            if cur == 'F':
                mult = 5
            if cur == '7':
                mult = 7
            if cur == 'L':
                mult = 11
            if cur == 'J':
                mult = 13
            ret += position_factor * mult
    print(ret)

def get_candidates(grid, i, j):
    if get_spot(grid, i, j) != '.':
        return []

    candidates = set(list('LJ-F7|'))

    top = get_spot(grid, i - 1, j)
    top_blocked = top in '#LJ-'
    top_available = top in 'F7|'

    left = get_spot(grid, i, j - 1)
    left_blocked = left in '#J7|'
    left_available = left in 'FL-'

    bottom = get_spot(grid, i + 1, j)
    bottom_blocked = bottom in '#F7-'
    bottom_available = bottom in 'LJ|'

    right = get_spot(grid, i, j + 1)
    right_blocked = right in '#FL|'
    right_available = right in 'J7-'

    if top_available:
        candidates.discard('7')
        candidates.discard('F')
        candidates.discard('-')

    if left_available:
        candidates.discard('L')
        candidates.discard('F')
        candidates.discard('|')

    if bottom_available:
        candidates.discard('L')
        candidates.discard('J')
        candidates.discard('-')

    if right_available:
        candidates.discard('7')
        candidates.discard('J')
        candidates.discard('|')

    if top_blocked:
        candidates.discard('L')
        candidates.discard('J')
        candidates.discard('|')

    if left_blocked:
        candidates.discard('J')
        candidates.discard('7')
        candidates.discard('-')

    if bottom_blocked:
        candidates.discard('7')
        candidates.discard('F')
        candidates.discard('|')

    if right_blocked:
        candidates.discard('L')
        candidates.discard('F')
        candidates.discard('-')

    return list(candidates)


def straightforward_solve(grid):
    q = []
    for i in range(n):
        for j in range(m):
            q.append((i, j))

    steps_since_last_set = 0
    while q:
        if steps_since_last_set > n * m:
            break

        i, j = q.pop()
        if get_spot(grid, i, j) != '.':
            continue

        candidates = get_candidates(grid, i, j)

        if len(candidates) == 1:
            grid[i][j] = candidates[0]
            steps_since_last_set = 0
        elif len(candidates) == 0:
            return None
        else:
            q.insert(0, (i, j))
            steps_since_last_set += 1

    return grid

def is_grid_fully_solved(grid):
    return all('.' not in row for row in grid)

def is_grid_one_path(grid):
    q = [(0, 0)]
    visited = {(0, 0)}
    while q:
        i, j = q.pop()
        cur = get_spot(grid, i, j)
        news = []
        if cur == '7':
            news = [(i, j - 1), (i + 1, j)]
        if cur == 'L':
            news = [(i, j + 1), (i - 1, j)]
        if cur == 'F':
            news = [(i, j + 1), (i + 1, j)]
        if cur == 'J':
            news = [(i, j - 1), (i - 1, j)]
        if cur == '-':
            news = [(i, j - 1), (i, j + 1)]
        if cur == '|':
            news = [(i - 1, j), (i + 1, j)]
        for x in news:
            if x in visited:
                continue
            visited.add(x)
            q.append(x)
    return len(visited) == sum(sum(1 if x != '#' else 0 for x in row) for row in grid)


def backtrack_solve(grid):
    if not grid:
        return None
    grid = straightforward_solve(grid)
    if not grid:
        return None
    if is_grid_fully_solved(grid):
        if not is_grid_one_path(grid):
            print('damn')
            return None
        return grid
    coords = None
    for i in range(n):
        if coords:
            break
        for j in range(m):
            if grid[i][j] == '.':
                coords = (i, j)
                break

    i, j = coords
    candidates = get_candidates(grid, i, j)
    snapshot_grid = grid
    # print('branch', len(candidates))
    for c in candidates:
        grid = copy.deepcopy(snapshot_grid)
        grid[i][j] = c
        grid = backtrack_solve(grid)
        if grid:
            return grid
        print('backtracked', len(candidates))


ret = 0

grid = backtrack_solve(start_grid)


print_grid(grid)
print_grid_score(grid)
