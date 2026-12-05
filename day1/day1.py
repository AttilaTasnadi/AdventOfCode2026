import sys
import itertools
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from input_reader import read_input
exCont = read_input(__file__, "ff")

arr = [int(x) for x in exCont.splitlines()]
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