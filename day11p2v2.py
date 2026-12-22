import math
from z3 import Solver, Int, solve, Optimize, simplify, Real

TEST = 1
import collections

path = "inputs/day11/real.txt"
if TEST:
    path = path.replace("real", "test")

file = open(path)
INF = 10000000000000000000000000000000000000000000
ranges = [(-INF, INF)]
import re

for i, line in enumerate(reversed(file.readlines())):
    line = line.strip()
    nx = []

    for start, end in ranges:
        if 'acc + ' in line:
            # print(line)
            m = re.search(r"acc \+ (-?\d+)", line)
            num = int(m.group(1))
            reversed = can - num
        else:
            m = re.search(r"(-?\d+) - acc", line)
            num = int(m.group(1))
            reversed = num - can

        testers = [reversed]
        if 'if' in line:
            testers.append(can)

        for testee in testers:
            acc = testee
            # print(acc, line)
            exec(line)
            # print(acc)
            if acc == can:
                nx.add(testee)
    candidates = nx
    # print(candidates, line)
    print(i, len(candidates))

print(len(candidates))