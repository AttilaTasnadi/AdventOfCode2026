from pathlib import Path
from itertools import permutations

with open(Path(__file__).with_name("p2.txt"), "r") as file:
    forest = file.read().strip()
            
def countSquare(forest: str) -> int:
    grid = forest.splitlines()
    squareCounter = 0
    for rowIndex in range(len(grid)):
        for columnIndex in range(len(grid[rowIndex])):
            if grid[rowIndex][columnIndex] == "#":
                for secoundHastag in range(columnIndex+1,len(grid[rowIndex])):
                    if grid[rowIndex][secoundHastag] == "#":
                        distance = secoundHastag - columnIndex
                        if rowIndex+distance >= len(grid):
                            continue
                        bottomLeft = grid[rowIndex+distance][columnIndex]
                        bottomRight = grid[rowIndex+distance][columnIndex+distance]
                        if bottomLeft == "#" and bottomRight == "#":
                            squareCounter += 1
    return squareCounter

#p1
print(countSquare(forest))

def collectPoints(forest: str) -> list:
    grid = forest.splitlines()
    points = []
    for rowIndex in range(len(grid)):
        row = grid[rowIndex]
        for colIndex in range(len(row)):
            if row[colIndex] == "#":
                points.append((rowIndex, colIndex))
    return points

def countRotatedSquares(forest: str) -> int:
    pts = set(collectPoints(forest))
    squares = set()

    for (x1, y1), (x2, y2) in permutations(pts, 2):
        dx = x2 - x1
        dy = y2 - y1
        p3 = (x2 - dy, y2 + dx)
        p4 = (x1 - dy, y1 + dx)
        if p3 in pts and p4 in pts:
            squares.add(frozenset([(x1, y1), (x2, y2), p3, p4]))

    return len(squares)

#p2
print(countRotatedSquares(forest))

