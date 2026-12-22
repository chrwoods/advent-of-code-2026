import copy
import math
from z3 import Solver, Int, solve, Optimize, simplify, Real

TEST = 1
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
    [print(''.join(row).replace('.', '·').replace('#', '█').replace('7', '┐').replace('F', '┌').replace('L', '└').replace('J', '┘').replace('-', '─').replace('|', '│')) for row in grid]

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

def get_neighbors(grid, i, j):
    news = []
    cur = get_spot(grid, i, j)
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
    return news

def is_grid_one_path(grid):
    q = [(0, 0)]
    visited = {(0, 0)}
    while q:
        i, j = q.pop()
        for x in get_neighbors(grid, i, j):
            if x in visited:
                continue
            visited.add(x)
            q.append(x)
    return len(visited) == sum(sum(1 if x != '#' else 0 for x in row) for row in grid)

def does_grid_have_loops(grid):
    # print_grid(grid)
    q = []
    for i in range(n):
        for j in range(m):
            q.append((i, j))
    visited = set()
    while q:
        i0, j0 = q.pop()
        if get_spot(grid, i0, j0) in '#.':
            continue
        if (i0, j0) in visited:
            continue
        visited.add((i0, j0))
        neighbors = get_neighbors(grid, i0, j0)
        if (len(neighbors) != 2):
            continue

        i1, j1 = i0, j0
        i2, j2 = neighbors[0]
        while True:
            if get_spot(grid, i2, j2) in '#.':
                break
            visited.add((i2, j2))
            if ((i2, j2) == (i0, j0)):
                return True
            neighbors = get_neighbors(grid, i2, j2)
            if neighbors[0] == (i1, j1):
                i1 = i2
                j1 = j2
                i2, j2 = neighbors[1]
            else:
                i1 = i2
                j1 = j2
                i2, j2 = neighbors[0]
    return False

def backtrack_solve(grid):
    if not grid:
        return None
    if does_grid_have_loops(grid) and not is_grid_fully_solved(grid):
        # print('not full, loops')
        return None
    grid = straightforward_solve(grid)
    if not grid:
        return None
    if is_grid_fully_solved(grid):
        if not is_grid_one_path(grid):
            print('full but loops')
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
        # print('backtracked', len(candidates))


ret = 0

grid = backtrack_solve(start_grid)

# grid = start_grid
# print(does_grid_have_loops(grid))

print_grid(grid)
print_grid_score(grid)
