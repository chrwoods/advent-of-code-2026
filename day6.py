import math

TEST = 0
import collections

path = "inputs/day6/real.txt"
if TEST:
    path = path.replace("real", "test")

file = open(path)
ret = 0

edges = collections.defaultdict(list)
for line in file.readlines():
    line = line.strip()
    a, bs = line.split('-')
    for b in bs.split(','):
        edges[a].append(b)
        edges[b].append(a)

n = int(math.sqrt(len(edges)))

# seen = set()
# while True:
#     sides = set()
#     corners = set()
#     middles = set()
#
#     for v, es1 in edges.items():
#         es = [e for e in es1 if e not in seen]
#         if len(es) == 2:
#             corners.add(v)
#         elif len(es) == 3:
#             sides.add(v)
#         elif len(es) == 4:
#             middles.add(v)
#
#     if len(middles) == 1:
#         print(middles)
#         break
#
#     seen = seen.union(corners)
#     seen = seen.union(sides)

seen = set()

sides = set()
corners = set()
middles = set()

for v, es1 in edges.items():
    es = [e for e in es1 if e not in seen]
    if len(es) == 2:
        corners.add(v)
    elif len(es) == 3:
        sides.add(v)
    elif len(es) == 4:
        middles.add(v)

coords = {}
cur = list(corners)[0]
coords[cur] = (0, 0)
for i in range(1, n):
    cur = [e for e in edges[cur] if e not in coords and e not in middles][0]
    coords[cur] = (0, i)
for i in range(1, n):
    cur = [e for e in edges[cur] if e not in coords and e not in middles][0]
    coords[cur] = (i, n - 1)
for i in range(1, n):
    cur = [e for e in edges[cur] if e not in coords and e not in middles][0]
    coords[cur] = (n - 1 , n - 1 - i)
for i in range(1, n - 1):
    cur = [e for e in edges[cur] if e not in coords and e not in middles][0]
    coords[cur] = (n - 1 - i, 0)

# print(coords)

q = list(middles)
while q:
    cur = q.pop()
    es = [e for e in edges[cur] if e in coords]
    if len(es) < 2:
        q.insert(0, cur)
        continue

    x1, y1 = coords[es[0]]
    x2, y2 = coords[es[1]]
    x = y = 0
    if x1 == x2:
        x = x1
        y = (y2 + y1) // 2
    elif y1 == y2:
        x = (x2 + x1) // 2
        y = y1
    else:
        x = x1
        y = y2
        if (x, y) in coords.values():
            x = x2
            y = y1
    coords[cur] = (x, y)

# hardcoded, laziness
def transform_coord(id):
    x, y = coords[id]
    return (x + 20, n - y + 25)

print(transform_coord('1'))
print(transform_coord('2'))
print(transform_coord('3'))
print(transform_coord('2026'))



