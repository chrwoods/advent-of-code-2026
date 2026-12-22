import math
from z3 import Solver, Int, solve, Optimize, simplify, Real

TEST = 0
import collections

path = "inputs/day12/real.txt"
n = 19
if TEST:
    path = path.replace("real", "test")
    n = 5

file = open(path)
ranges = [(2026, 2026)]
import re

mundane = {}
recursive = {}

def get_neighbors(point):
    i, j = point
    neighbors = []
    for x, y in ((-1, 0), (1, 0), (0, 1), (0, -1)):
        i2, j2 = i + x, j + y
        if i2 < 0 or i2 >= n or j2 < 0 or j2 >= n:
            continue
        neighbors.append((i2, j2))
    return neighbors

def get_distance_between_points(grid, start, end):
    visited = {start}
    i = 0
    q = [start]
    while q:
        nx = []
        i += 1
        for point in q:
            for neigh in get_neighbors(point):
                if grid[neigh[0]][neigh[1]] == '#':
                    continue
                if neigh not in visited:
                    visited.add(neigh)
                    nx.append(neigh)
                    if neigh == end:
                        return i
        q = nx
    return None


while True:
    line = file.readline()
    if not line:
        break
    m = re.search(r"Room \"(.*)\"", line)
    key = m.group(1)
    file.readline()
    recursive_grid = []
    for _ in range(n):
        recursive_grid.append(list(file.readline().strip()))

    file.readline()
    mundane_grid = []
    for _ in range(n):
        mundane_grid.append(list(file.readline().strip()))

    file.readline()
    file.readline()

    mundane[key] = mundane_grid
    recursive[key] = recursive_grid

def get_shortcuts(grid):
    mid = n // 2
    top = (0, mid)
    left = (mid, 0)
    right = (mid, n - 1)
    bottom = (n - 1, mid)
    dists = {}
    dists['-'] = get_distance_between_points(grid, left, right)
    dists['|'] = get_distance_between_points(grid, top, bottom)
    dists['F'] = get_distance_between_points(grid, bottom, right)
    dists['J'] = get_distance_between_points(grid, top, left)
    dists['L'] = get_distance_between_points(grid, top, right)
    dists['7'] = get_distance_between_points(grid, left, bottom)
    return dists

dists = {}
for key in mundane:
    dists[key] = get_shortcuts(mundane[key])

# print(dists)

import heapq
def solve_recursive_shortcut(grid, key_distances):
    edges = collections.defaultdict(dict)
    for i in range(n):
        for j in range(n):
            cur = grid[i][j]
            top = (i - 0.5, j)
            left = (i, j - 0.5)
            right = (i, j + 0.5)
            bottom = (i + 0.5, j)
            # print(key_distances, cur, key)
            distances = key_distances[cur]
            if distances['-'] is not None:
                edges[left][right] = distances['-']
                edges[right][left] = distances['-']
            if distances['|'] is not None:
                edges[top][bottom] = distances['|']
                edges[bottom][top] = distances['|']
            if distances['F'] is not None:
                edges[bottom][right] = distances['F']
                edges[right][bottom] = distances['F']
            if distances['J'] is not None:
                edges[left][top] = distances['J']
                edges[top][left] = distances['J']
            if distances['7'] is not None:
                edges[left][bottom] = distances['7']
                edges[bottom][left] = distances['7']
            if distances['L'] is not None:
                edges[top][right] = distances['L']
                edges[right][top] = distances['L']

    def djikstras(start):
        distances = collections.defaultdict(lambda: 10000000000000000000)
        distances[start] = 0
        pq = [(0, start)]

        while pq:
            current_dist, node = heapq.heappop(pq)
            if current_dist > distances[node]:
                continue

            for neighbor, weight in edges[node].items():
                distance = current_dist + weight + 1
                if distance < distances[neighbor]:
                    distances[neighbor] = distance
                    heapq.heappush(pq, (distance, neighbor))
        return distances

    mid = n // 2
    top = (-0.5, mid)
    left = (mid, -0.5)
    right = (mid, n - 0.5)
    bottom = (n - 0.5, mid)

    shortcuts = {}
    from_top = djikstras(top)
    shortcuts['L'] = from_top[right] - 1
    shortcuts['J'] = from_top[left] - 1
    shortcuts['|'] = from_top[bottom] - 1
    from_left = djikstras(left)
    shortcuts['-'] = from_left[right] - 1
    shortcuts['7'] = from_left[bottom] - 1
    from_bottom = djikstras(bottom)
    shortcuts['F'] = from_bottom[right] - 1

    return shortcuts


def get_recursive_shortcuts(dists):
    new_dists = {}
    for key in recursive:
        new_dists[key] = solve_recursive_shortcut(recursive[key], dists)
    return new_dists

for i in range(9):
    dists = get_recursive_shortcuts(dists)
    print(i, dists['T']['-'])