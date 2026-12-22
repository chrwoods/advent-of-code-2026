import math
from z3 import Solver, Int, solve, Optimize, simplify, Real

TEST = 0
import collections

seed = 'rbpvndfg'
start = 1626
length = 16
if TEST:
    seed = 'abcde'
    start = 60
    length = 8


start += 100000000000000
KEEP_IN_BUFFER = math.ceil(math.sqrt((start + length) * 2)) * 2 + 50000

cur = seed
i = 1
total_length = len(cur)
tail = ''
while total_length < start + length:
    total_length += i
    if len(cur) <= KEEP_IN_BUFFER:
        cur += cur[i - 1:2 * i - 1][::-1]
        # print(len(cur))
    i += 1

i -= 1
tail = cur[i - 1:2 * i - 1][::-1]
# print(start, total_length, i)
print(tail[start - (total_length - i) - 1: start - (total_length - i) + length - 1])
# print(KEEP_IN_BUFFER)
# print(cur[start - 1:start + length - 1])