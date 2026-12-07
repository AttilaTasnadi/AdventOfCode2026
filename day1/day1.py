import itertools
from pathlib import Path

with open(Path(__file__).with_name("p2.txt"), "r") as file:
   program = file.read().strip()

arr = [int(x) for x in program.splitlines()]
arr.sort()
myDict = {}
for key, group in itertools.groupby(arr):
   myDict[key] = len(list(group))

#p1
myDict = dict(sorted(myDict.items(), key=lambda x: x[1], reverse=True))
print("P1: " + str(list(myDict.keys())[0] * list(myDict.keys())[1] * list(myDict.keys())[2]))

#p2
myDict = dict(sorted(myDict.items(), key=lambda x: x[1]))
print("P2: " + str(list(myDict.keys())[0] * list(myDict.keys())[1] * list(myDict.keys())[2]))