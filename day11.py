import math
from z3 import Solver, Int, solve, Optimize, simplify, Real

TEST = 0
import collections

path = "inputs/day11/real.txt"
if TEST:
    path = path.replace("real", "test")

file = open(path)
acc = 2026

for line in file.readlines():
    line = line.strip()
    if "if" in line:
        line += " else acc"
    exec(line)

print(acc)