from pathlib import Path

with open(Path(__file__).with_name("p2.txt"), "r") as file:
    input = file.read().splitlines()

def isCorrect(myList, positions):
    values = {myList[p] for p in positions}
    return len(values) == 1 or (len(values) == 2 and "?" in values)

def part1(inp):
    instructions = 0
    for row in inp:
        for perm in range(1, len(row) + 1):
            allGood = True
            for start in range(perm):          
                pos = []
                for i in range(start, len(row), perm):
                    pos.append(i)
                if not isCorrect(row, pos):
                    allGood = False
                    break
            if allGood:
                instructions += perm
                break
    return instructions
    
def part2(input):
    row = "".join(input)
    for perm in range(1, len(row) + 1):
        allGood = True
        for start in range(perm):
            pos = []
            for i in range(start, len(row), perm):
                pos.append(i)
            if not isCorrect(row, pos):
                allGood = False
                break
        if allGood:
            return perm


print(part1(input))
print(part2(input))

