TEST = 1
import collections

path = "inputs/day3/real.txt"
if TEST:
    path = path.replace("real", "test")

file = open(path)
ret = 0
coll = collections.defaultdict(int)

coords = set()

for i, line in enumerate(file.readlines()):
    for j, c in enumerate(line.strip()):
        # print(i, j, c)
        if (c == '#'):
            coords.add((i, j))

coords_list = sorted(list(coords))
# for i in range(len(coords_list)):
#     a, b = coords_list[i]
#     for j in range(i + 1, len(coords_list)):
#         c, d = coords_list[j]
#
#         if (c - a) == (d - b):
#             if (a, d) in coords and (c, b) in coords:
#                 ret += 1
#                 print(a, b, c, d)


for i in range(len(coords_list)):
    a, b = coords_list[i]
    for j in range(i + 1, len(coords_list)):
        c, d = coords_list[j]

        x = d - b
        y = a - c
        if (a + x, b + y) in coords and (c + x, d + y) in coords:
            ret += 1
            print(a, b, c, d)

print(ret // 2)
