from pathlib import Path
from functools import cache
import numpy as np

with open(Path(__file__).with_name("p2.txt"), "r") as file:
    rows = file.read().splitlines()

definitions = {}
for row in rows:
    if row.strip():
        name, _, *rest = row.split()
        definitions[name] = rest

def parse_pair(text):
    x, y = text.split(",")
    return int(x), int(y)

@cache
def resolve(name):
    match definitions[name]:
        case ["at", coords]:
            return parse_pair(coords)
        case [offset, "from", ref]:
            dx, dy = parse_pair(offset)
            x, y = resolve(ref)
            return x + dx, y + dy
        case ["between", first, "and", second]:
            x1, y1 = resolve(first)
            x2, y2 = resolve(second)
            return (x1 + x2) // 2, (y1 + y2) // 2
        case _:
            raise ValueError(f"Unknown format: {name}")

print(resolve("SHOVEL"))

#got the ide from other solutions
def find(target):
    text = Path(__file__).with_name("p2.txt").read_text()
    rows = [line.split() for line in text.splitlines() if line.strip()]

    names = []
    for row in rows:
        for word in row:
            if word.isupper() and word not in names:
                names.append(word)

    A = np.zeros((len(rows), len(names)))
    b = np.zeros((len(rows), 2))

    for i, row in enumerate(rows):
        name = names.index(row[0])

        if row[2] == "at":            # X = coordinate
            A[i, name] += 1
            b[i] = row[3].split(",")
        elif row[2] == "between":   
            """
                    A is between A and B
                    A = (A + B) / 2
                    2·A = A + B
                    2·A - A - B = 0
            """  
            A[i, name] += 2
            A[i, names.index(row[3])] -= 1
            A[i, names.index(row[5])] -= 1

        else:                         # X - P = relocate
            A[i, name] += 1
            A[i, names.index(row[4])] -= 1
            b[i] = row[2].split(",")

    # 4. Megoldás
    solution = np.linalg.lstsq(A, b, rcond=None)[0]

    x, y = solution[names.index(target)]
    return round(float(x)), round(float(y))


print("X", find("X"))