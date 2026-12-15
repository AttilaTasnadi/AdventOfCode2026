from pathlib import Path
from collections import defaultdict, deque

with open(Path(__file__).with_name("p2.txt"), "r") as file:
    rows = file.read().splitlines()

def getData(inp):
    neighbors = defaultdict(set)
    for line in inp:
        node, others = line.split("-")
        for other in others.split(","):
            neighbors[int(node)].add(int(other))
            neighbors[int(other)].add(int(node))

    corners = []
    for key, value in neighbors.items():
        if len(value) == 2:
            corners.append(key)
            
    return sorted(corners),neighbors

corners, neighbors = getData(rows)

def bfs(start, neighbors):
    dist = {start: 0}
    queue = deque([start])
    while queue:
        cur = queue.popleft()
        for nxt in neighbors[cur]:
            if nxt not in dist:
                dist[nxt] = dist[cur] + 1
                queue.append(nxt)
    return dist

def findMiddle(corners, neighbors):
    dists = [bfs(c, neighbors) for c in corners]
    return min(neighbors, key=lambda n: max(d[n] for d in dists))

#For part2 I needed to use AI :'(
def layout(corners, neighbors):
    c0 = corners[0]
    d0 = bfs(c0, neighbors)
    c1 = min(corners[1:], key=lambda c: d0[c])
    d1 = bfs(c1, neighbors)
    w = d0[c1]
    return {n: ((d0[n] - d1[n] + w) // 2, (d0[n] + d1[n] - w) // 2)
            for n in neighbors}

def orient(pos, targets):
    for swap in (False, True):
        for sx in (1, -1):
            for sy in (1, -1):
                def t(p):
                    x, y = p
                    if swap:
                        x, y = y, x
                    return sx * x, sy * y

                first = next(iter(targets))
                tx, ty = t(pos[first])
                ox, oy = targets[first][0] - tx, targets[first][1] - ty

                def apply(n):
                    x, y = t(pos[n])
                    return x + ox, y + oy

                if all(apply(k) == v for k, v in targets.items()):
                    return apply
    raise ValueError("nincs megfelelő transzformáció")


corners, neighbors = getData(rows)
pos = layout(corners, neighbors)

targets = {1: (47, 30), 2: (29, 59), 3: (56, 35)}
apply = orient(pos, targets)

print(findMiddle(corners, neighbors))
print(apply(2026))