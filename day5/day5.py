from pathlib import Path
from itertools import product

with open(Path(__file__).with_name("p1.txt"), "r") as file:
    rows = file.read().splitlines()


def getDigits(button):
    return [int(i) for i in button if i.isdigit()]


def fits(number, maxDigits):
    return maxDigits is None or len(str(number)) <= maxDigits


def doOper(operation, temp, maxDigits=None):
    match operation:
        case _ if "*" in operation:
            new = temp * getDigits(operation)[0]
            if fits(new, maxDigits):
                temp = new
        case _ if "/" in operation:
            temp //= getDigits(operation)[0]
        case _ if "->" in operation:
            digs = getDigits(operation)
            temp = int(str(temp).replace(str(digs[0]), str(digs[1])))
        case _ if "oct" in operation:
            new = int(oct(temp)[2:])
            if fits(new, maxDigits):
                temp = new
        case _ if "bksp" in operation:
            temp //= 10
        case _:
            new = int(str(temp) + str(getDigits(operation)[0]))
            if fits(new, maxDigits):
                temp = new
    return temp


def createButtons(inp, numOfButtons):
    elements = inp[0].split(" ")
    variants = []
    for i in range(1, numOfButtons + 1):
        for j in product(elements, repeat=i):
            variants.append("".join(j))
    return variants


def part1(inp, numOfButtons):
    vals = set()
    for row in createButtons(inp, numOfButtons):
        temp = 0
        for operation in row.split("]["):
            temp = doOper(operation, temp)
        vals.add(temp)
    return sum(vals)


def part2(inp, maxDigits):
    buttons = inp[0].split(" ")
    reached = {0}
    queue = [0]
    for value in queue:
        for button in buttons:
            new = doOper(button, value, maxDigits)
            if new not in reached:
                reached.add(new)
                queue.append(new)

    return sum(reached)


print(part1(rows, 3))      
print(part2(rows, 4))      