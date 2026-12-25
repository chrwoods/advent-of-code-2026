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

def get_inverse(can, line):
    rets = []
    if 'if' in line and 'else' not in line:
        line += ' else acc'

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
            rets.append(testee)
    return rets

def line_to_lambda(line):
    good_clause = lambda y: True
    if 'if' in line:
        if 'acc <' in line:
            m = re.search(r"acc < (-?\d+)", line)
            num2 = int(m.group(1))
            good_clause = lambda y: y < num2
        else:
            m = re.search(r"acc > (-?\d+)", line)
            num2 = int(m.group(1))
            good_clause = lambda y: y > num2

    if 'acc + ' in line:
        # print(line)
        m = re.search(r"acc \+ (-?\d+)", line)
        num = int(m.group(1))
        return lambda x: (x + num) if good_clause(x) else x
    else:
        m = re.search(r"(-?\d+) - acc", line)
        num = int(m.group(1))
        return lambda x: (num - x) if good_clause(x) else x

def get_inverse_ranges(range, line):
    rets = []
    start, end = range
    if 'if' in line and 'else' not in line:
        line += ' else acc'

    if 'acc + ' in line:
        # print(line)
        m = re.search(r"acc \+ (-?\d+)", line)
        num = int(m.group(1))
        new_start = start - num
        new_end = end - num
    else:
        m = re.search(r"(-?\d+) - acc", line)
        num = int(m.group(1))
        new_start = num - end
        new_end = num - start

    new_range = (new_start, new_end)
    if 'if' not in line:
        return [new_range]

    def is_valid(num):
        acc = line_to_lambda(line)(num)
        # print(line, line_to_lambda(line))
        # print(num, acc, line, start, end)
        return start <= acc <= end

    def get_valid_subrange(test_range):
        # print('Test Range', test_range, range, line)
        ts, te = test_range
        if is_valid(ts) and is_valid(te):
            # print('branch A')
            return (ts, te)
        elif is_valid(ts):
            # print('branch B')
            bad = te
            good = ts
            while good < bad - 1:
                mid = (good + bad) // 2
                if is_valid(mid):
                    good = mid
                else:
                    bad = mid
            # print('end result', (ts, good))
            return (ts, good)
        elif is_valid(te):
            # print('branch C')
            bad = ts
            good = te
            while bad < good - 1:
                mid = (good + bad) // 2
                if is_valid(mid):
                    good = mid
                else:
                    bad = mid
            return (good, te)
        else:
            return None

    test_ranges = [range, new_range]
    # print(test_ranges)
    for test_range in test_ranges:
        new_range = get_valid_subrange(test_range)
        if new_range:
            rets.append(new_range)

    # print(rets)
    return rets

def combine_ranges(ranges):
    ranges = sorted(ranges)
    new_ranges = []
    cur = None
    for range in ranges:
        if not cur:
            cur = range
            continue
        if range[0] <= cur[1] + 1:
            cur = (cur[0], max(range[1], cur[1]))
        else:
            new_ranges.append(cur)
            cur = range
    if cur:
        new_ranges.append(cur)
    return new_ranges

# print(combine_ranges([(0, 0), (1, 1), (3, 3), (5, 6), (5, 8), (7, 9)]))
# print(get_inverse_ranges((1, 50), 'acc = acc + -30'))
# print(get_inverse_ranges((1, 50), 'acc = 30 - acc'))
#
def test_transformations(old_ranges, new_ranges, line):
    # print()
    # print('TESTING TRANSFORMATIONS')
    # print(old_ranges)
    # print(new_ranges)
    # print(line)

    func = line_to_lambda(line)
    for new_range in new_ranges:
        start, end = new_range
        for i in range(start, end + 1):
        # for i in [start, end]:
            j = func(i)
            if not any(a <= j <= b for a, b in old_ranges):
                print('VIOLATION:', i, line)

for i, line in enumerate(reversed(file.readlines())):
    line = line.strip()

    nx = []
    for rang in ranges:
        nx.extend(get_inverse_ranges(rang, line))
    # print(i, line, nx)
    nx = combine_ranges(nx)
    # test_transformations(ranges, nx, line)
    ranges = nx
    # print(i, ranges)
    # print(i)
    # if i >= 90:
    #     break

ret = 0
for range in ranges:
    ret += range[1] - range[0] + 1
print(ranges)
print(ret)
