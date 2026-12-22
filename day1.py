TEST = 0
import collections

path = "inputs/day1/real.txt"
if TEST:
    path = path.replace("real", "test")

file = open(path)
ret = 0
coll = collections.defaultdict(int)

for line in file.readlines():
    i = int(line.strip())
    coll[i] += 1

keys = list(coll.keys())
keys.sort(key=lambda x: coll[x])

print(keys[0] * keys[1] * keys[2])