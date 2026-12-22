import math
from z3 import Solver, Int, solve, Optimize, simplify, Real

TEST = 0
import collections

path = "inputs/day9/real.txt"
if TEST:
    path = path.replace("real", "test")

file = open(path)
ret = 0

grid = []
for line in file.readlines():
    grid.append(list(line.strip()))

n = len(grid)
m = len(grid[0])

q = []
for i in range(n):
    for j in range(m):
        q.append((i, j))

def get_spot(i, j):
    if i < 0 or i >= n or j < 0 or j >= m:
        return '#'
    return grid[i][j]

def print_grid():
    [print(''.join(row)) for row in grid]

def print_grid_score():
    ret = 0
    for i in range(n):
        for j in range(m):
            position_factor = 1 + i + j * 1000
            cur = get_spot(i, j)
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

steps = 0
while q:
    steps += 1
    if steps > 600000:
        break

    i, j = q.pop()
    if get_spot(i, j) != '.':
        continue

    top = get_spot(i - 1, j)
    top_blocked = top in '#LJ-'
    top_available = top in 'F7|'

    left = get_spot(i, j - 1)
    left_blocked = left in '#J7|'
    left_available = left in 'FL-'

    bottom = get_spot(i + 1, j)
    bottom_blocked = bottom in '#F7-'
    bottom_available = bottom in 'LJ|'

    right = get_spot(i, j + 1)
    right_blocked = right in '#FL|'
    right_available = right in 'J7-'

    cur = '.'
    if top_blocked:
        if left_blocked:
            cur = 'F'
        elif bottom_blocked:
            cur = '-'
        elif right_blocked:
            cur = '7'
    elif left_blocked:
        if bottom_blocked:
            cur = 'L'
        elif right_blocked:
            cur = '|'
    elif bottom_blocked and right_blocked:
        cur = 'J'

    if top_available:
        if left_available:
            cur = 'J'
        elif bottom_available:
            cur = '|'
        elif right_available:
            cur = 'L'
    elif left_available:
        if bottom_available:
            cur = '7'
        elif right_available:
            cur = '-'
    elif bottom_available and right_available:
        cur = 'F'

    if cur != '.':
        grid[i][j] = cur
    else:
        q.insert(0, (i, j))

print_grid()
print_grid_score()
