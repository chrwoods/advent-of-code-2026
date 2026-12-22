import math
from z3 import Solver, Int, solve, Optimize, simplify, Real

TEST = 0
import collections

path = "inputs/day7/real.txt"
if TEST:
    path = path.replace("real", "test")

file = open(path)
ret = 0

symbols = {}
def get_symbols(point):
    x = point + '_x'
    y = point + '_y'
    if x not in symbols:
        symbols[x] = Real(x)
    if y not in symbols:
        symbols[y] = Real(y)
    return symbols[x], symbols[y]

constraints = []
for line in file.readlines():
    line = line.strip()
    if 'is at' in line:
        s, xy = line.split(' is at ')
        sx, sy = get_symbols(s)
        x, y = xy.split(',')
        constraints.append(sx == int(x))
        constraints.append(sy == int(y))
    elif 'from' in line:
        axy, b = line.split(' from ')
        a, xy = axy.split(' is ')
        x, y = xy.split(',')
        ax, ay = get_symbols(a)
        bx, by = get_symbols(b)
        constraints.append(ax == (bx + int(x)))
        constraints.append(ay == (by + int(y)))
    elif 'is between' in line:
        a, bc = line.split(' is between ')
        b, c = bc.split(' and ')
        ax, ay = get_symbols(a)
        bx, by = get_symbols(b)
        cx, cy = get_symbols(c)
        constraints.append(ax == ((bx + cx) / 2))
        constraints.append(ay == ((by + cy) / 2))


# print(solve(constraints))
s = Solver()
s.add(constraints)
print(s.check())
m = s.model()
x, y = get_symbols('X')
print(m[x], m[y])