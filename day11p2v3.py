import math
from z3 import Solver, Int, solve, Optimize, simplify, Real

TEST = 0
import collections

path = "inputs/day11/real.txt"
if TEST:
    path = path.replace("real", "test")

file = open(path)
ranges = [(2026, 2026)]
import re

for i, line in enumerate(reversed(file.readlines())):
    line = line.strip()
    if 'if' in line:
        line += ' else acc'

    nx = []
    for start, end in ranges:
        if 'acc + ' in line:
            # print(line)
            m = re.search(r"acc \+ (-?\d+)", line)
            num = int(m.group(1))
            new_range = (start - num, end - num)
        else:
            m = re.search(r"(-?\d+) - acc", line)
            num = int(m.group(1))
            new_range = (num - end, num - start)
        #
        # testers = [reversed]
        if 'if' in line:
            if '<' in line:
                m = re.search(r"acc < (-?\d+)", line)
                num = int(m.group(1))
            else:
                m = re.search(r"acc > (-?\d+)", line)
                num = int(m.group(1))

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