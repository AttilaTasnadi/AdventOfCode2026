from pathlib import Path

with open(Path(__file__).with_name("p2.txt"), "r") as file:
    input = file.read().splitlines()

def isCorrect(lista, poziciok):
    ertekek = {lista[p] for p in poziciok}
    return len(ertekek) == 1 or (len(ertekek) == 2 and "?" in ertekek)

def part1(inp):
    instructions = 0
    for row in inp:
        for perm in range(1, len(row) + 1):
            mind_jo = True
            for start in range(perm):          
                pos = []
                for i in range(start, len(row), perm):
                    pos.append(i)
                if not isCorrect(row, pos):
                    mind_jo = False
                    break
            if mind_jo:
                instructions += perm
                break
    return instructions
    
def part2(input):
    row = "".join(input)
    for perm in range(1, len(row) + 1):
        mind_jo = True
        for start in range(perm):
            pos = []
            for i in range(start, len(row), perm):
                pos.append(i)
            if not isCorrect(row, pos):
                mind_jo = False
                break
        if mind_jo:
            return perm


print(part1(input))
print(part2(input))

