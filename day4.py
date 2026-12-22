TEST = 0
import collections

path = "inputs/day4/real.txt"
if TEST:
    path = path.replace("real", "test")

file = open(path)
ret = 0

x = ''
for line in file.readlines():
    x += line.strip()

line = x
poses = collections.defaultdict(list)
for i, c in enumerate(line.strip()):
    if c == '?':
        continue
    poses[c].append(i)
for i in range(1, len(line.strip()) + 1):
    locs = [None] * i
    valid = True
    for c, poss in poses.items():
        for p in poss:
            if not valid:
                break
            if locs[p % i] and locs[p % i] != c:
                valid = False
                break
            locs[p % i] = c
    if valid:
        print(i)
        ret += i
        break


print(ret)