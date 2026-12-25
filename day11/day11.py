from pathlib import Path

def intersect(intervals, lo, hi):
    return [(max(a, lo), min(b, hi)) for a, b in intervals
            if max(a, lo) <= min(b, hi)]

def merge(intervals):
    result = []
    for a, b in sorted(intervals):
        if result and a <= result[-1][1] + 1:      
            result[-1] = (result[-1][0], max(result[-1][1], b))
        else:
            result.append((a, b))
    return result

def reverse_step(line, intervals):
    t = line.split()
    a, op, b = t[2:5]

    if a == "acc":                                 
        c = int(b) if op == "+" else -int(b)
        before = [(l - c, h - c) for l, h in intervals]
    elif op == "+":                                 
        c = int(a)
        before = [(l - c, h - c) for l, h in intervals]
    else:                                           
        c = int(a)
        before = [(c - h, c - l) for l, h in intervals]

    if len(t) == 5:
        return merge(before)

    limit = int(t[8])
    if t[7] == "<":
        yes, no = (-INF, limit - 1), (limit, INF)
    else:
        yes, no = (limit + 1, INF), (-INF, limit)

    return merge(intersect(before, *yes) + intersect(intervals, *no))

INF = float("inf")

with open(Path(__file__).with_name("p2.txt"), "r") as file:
    rows = file.read().splitlines()

acc = 2026
for i in rows:
    match i.split():
        case ["acc", "=", "acc", "+", val]:
            acc += int(val)
        case ["acc", "=", "acc", "-", val]:
            acc -= int(val)
        case ["acc", "=", val, "+", "acc"]:
            acc = int(val) + acc
        case ["acc", "=", val, "-", "acc"]:
            acc = int(val) - acc
        case ["acc", "=", "acc", "+", val, "if", "acc", "<", limit]:
            if acc < int(limit):
                acc += int(val)
        case ["acc", "=", "acc", "+", val, "if", "acc", ">", limit]:
            if acc > int(limit):
                acc += int(val)
        case ["acc", "=", "acc", "-", val, "if", "acc", "<", limit]:
            if acc < int(limit):
                acc -= int(val)
        case ["acc", "=", "acc", "-", val, "if", "acc", ">", limit]:
            if acc > int(limit):
                acc -= int(val)
        case ["acc", "=", val, "+", "acc", "if", "acc", "<", limit]:
            if acc < int(limit):
                acc = int(val) + acc
        case ["acc", "=", val, "+", "acc", "if", "acc", ">", limit]:
            if acc > int(limit):
                acc = int(val) + acc
        case ["acc", "=", val, "-", "acc", "if", "acc", "<", limit]:
            if acc < int(limit):
                acc = int(val) - acc
        case ["acc", "=", val, "-", "acc", "if", "acc", ">", limit]:
            if acc > int(limit):
                acc = int(val) - acc
print(acc)

ids = [(2026, 2026)]
for i, row in enumerate(reversed(rows), 1):
    ids = reverse_step(row, ids)

print("IDs ", sum(b - a + 1 for a, b in ids))

