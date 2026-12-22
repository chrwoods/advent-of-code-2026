TEST = 0
import collections

path = "inputs/day2/real.txt"
if TEST:
    path = path.replace("real", "test")

file = open(path)
ret = 0
cur = 0

positions = {
    'r': 6,
    'o': 1,
    'y': 2,
    'g': 3,
    'b': 4,
    'v': 5
}
indices = []

line = file.readline()
for c in line:
    pos = positions[c]
    indices.append(positions[c])

indices.sort(reverse=True)

for pos in indices:
    if pos <= cur:
        ret += 6
    ret += pos - cur
    cur = pos
    # print(ret)

print(ret)