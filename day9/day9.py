from pathlib import Path

#----------------------------------------------------------------------
def caclMicrosec(res):
    total = 0
    for idx, i in enumerate(res):
        for jdx, j in enumerate(i):
            if j == "#" or j == ".":
                continue
            else:
                formula = (1 + idx + (jdx*1000)) * microSecs[j]
                total += formula
    return total
#----------------------------------------------------------------------
def createGrid(inp):
    grid = {}
    for r, row in enumerate(inp):
        for c, ch in enumerate(row):
            grid[(r, c)] = ch

    return grid
#----------------------------------------------------------------------
def createResult(gridToPass):
    result = []
    for r, row in enumerate(rows):
        line = ""
        for c in range(len(row)):
            line += gridToPass[(r, c)]
        result.append(line)

    return result
#----------------------------------------------------------------------

with open(Path(__file__).with_name("p2.txt"), "r") as file:
    rows = file.read().splitlines()

#----------------------------------------------------------------------
directions = {"N": (-1, 0), "W": (0, -1), "S": (1, 0), "E": (0, 1)}
#----------------------------------------------------------------------
pointsToUs = {
    "N": "|7F",
    "S": "|LJ",
    "E": "-7J",
    "W": "-FL",
}
#----------------------------------------------------------------------
SHAPES = {
    frozenset("NS"): "|",
    frozenset("EW"): "-",
    frozenset("NE"): "L",
    frozenset("NW"): "J",
    frozenset("SE"): "F",
    frozenset("SW"): "7",
}
#----------------------------------------------------------------------
microSecs = {
    "|" : 2,
    "-" : 3,
    "F" : 5,
    "7" : 7,
    "L" : 11,
    "J" : 13
}
#----------------------------------------------------------------------

#p1
grid = createGrid(rows)

changed = True
while changed:
    changed = False
    for (r, c), ch in list(grid.items()):
        if ch != ".":
            continue

        possible = []
        forced = []
        for name, (dr, dc) in directions.items():
            n = grid.get((r + dr, c + dc))
            if n == ".":
                possible.append(name)
            elif n is not None and n in pointsToUs[name]:
                possible.append(name)
                forced.append(name)

        if len(forced) == 2:
            dirs = forced
        elif len(possible) == 2:
            dirs = possible
        else:
            continue

        grid[(r, c)] = SHAPES[frozenset(dirs)]
        changed = True


result = createResult(grid)
print("\n".join(result))
print("P1 res: " + str(caclMicrosec(result)))

OPENINGS = {
    "F": [(1, 0), (0, 1)],  "7": [(1, 0), (0, -1)],
    "L": [(-1, 0), (0, 1)], "J": [(-1, 0), (0, -1)],
    "|": [(-1, 0), (1, 0)], "-": [(0, -1), (0, 1)],
}


def move(cell, direction):
    return (cell[0] + direction[0], cell[1] + direction[1])


def connect(a, b, done, maybe, end):
    (x, size_a), (y, size_b) = end[a], end[b]
    if x == b and size_a < len(done):
        return False
    maybe[a] -= {b}
    maybe[b] -= {a}
    done[a] |= {b}
    done[b] |= {a}
    if x != b:
        size = size_a + size_b
        end[x], end[y] = (y, size), (x, size)
        if size < len(done) and y in maybe[x]:
            maybe[x] -= {y}
            maybe[y] -= {x}
    return True


def fill_certain(done, maybe, end):
    todo = list(done)
    while todo:
        a = todo.pop()
        need = 2 - len(done[a])
        if need < 0 or len(maybe[a]) < need:
            return False
        if not maybe[a]:
            continue
        if need == 0:                       
            for b in maybe[a]:
                maybe[b] -= {a}
                todo.append(b)
            maybe[a] = frozenset()
        elif len(maybe[a]) == need:         
            b = next(iter(maybe[a]))
            touched = [a, b, end[a][0], end[b][0]]
            if not connect(a, b, done, maybe, end):
                return False
            todo += touched
    return True


def all_reachable(done, maybe):
    first = next(iter(done))
    seen, todo = {first}, [first]
    while todo:
        a = todo.pop()
        for b in done[a] | maybe[a]:
            if b not in seen:
                seen.add(b)
                todo.append(b)
    return len(seen) == len(done)


def search(done, maybe, end):
    stack = [(done, maybe, end)]
    while stack:
        done, maybe, end = stack.pop()
        if not fill_certain(done, maybe, end) or not all_reachable(done, maybe):
            continue
        unfinished = [c for c in done if len(done[c]) < 2]
        if not unfinished:
            return done

        a = min(unfinished, key=lambda c: (len(maybe[c]) + len(done[c]), -len(done[c])))
        b = next(iter(maybe[a]))

        no_maybe = maybe.copy()
        no_maybe[a] -= {b}
        no_maybe[b] -= {a}
        stack.append((done.copy(), no_maybe, end.copy()))

        if connect(a, b, done, maybe, end):
            stack.append((done, maybe, end))
    return None


def solve(grid):
    cells = dict.fromkeys(c for c, ch in grid.items() if ch == "." or ch in OPENINGS)
    if not cells:
        return grid.copy()
    dirs = [(0, 1), (0, -1), (1, 0), (-1, 0)]
    done = {c: frozenset() for c in cells}
    maybe = {c: frozenset(move(c, d) for d in dirs if move(c, d) in cells) for c in cells}
    end = {c: (c, 1) for c in cells}

    for c in cells:
        if grid[c] in OPENINGS:
            wanted = {move(c, d) for d in OPENINGS[grid[c]]}
            if not wanted <= maybe[c] | done[c]:
                return None
            for other in maybe[c] - wanted:
                maybe[other] -= {c}
            maybe[c] &= wanted

    done = search(done, maybe, end)
    if done is None:
        return None

    result = grid.copy()
    for c in cells:
        for ch, ds in OPENINGS.items():
            if {move(c, d) for d in ds} == done[c]:
                result[c] = ch
    return result

solution = solve(createGrid(result))
print("\n".join(createResult(solution)))
print("P2 res: " + str(caclMicrosec(createResult(solution))))