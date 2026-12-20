from pathlib import Path
from functools import cache

with open(Path(__file__).with_name("p2.txt"), "r") as file:
    rows = file.read().splitlines()

def getSeed(row):
    return row.split(" ")[1]

def getPasspassword_start(row):
    return int(row.split(" ")[2])

def getPassLen(row):
    return int(row.split(" ")[2])

#p1
#at p2 max rec error :D
seed = getSeed(rows[0])
password_start = getPasspassword_start(rows[1])
password_length = getPassLen(rows[2])

def buildStr(s, n, needed):
    if len(s) >= needed:                    
        return s
    chunk = s[n - 1 : n - 1 + n]           
    return buildStr(s + "".join(reversed(chunk)), n + 1, needed)

s = buildStr(seed, 1, password_start - 1 + password_length)
password = s[password_start - 1 : password_start - 1 + password_length]
print("P1: " + password)

#p2
password_start += 100000000000000
@cache
def char_at(p):
    if p < len(seed):
        return seed[p]

    n = 1
    length = len(seed)              
    while length + n <= p:          
        length += n
        n += 1
    
    k = p - length                  
    chunk = range(n - 1, n - 1 + n) 
    src = list(reversed(chunk))[k]  
    return char_at(src)

start = password_start - 1
print("".join(char_at(i) for i in range(start, start + password_length)))


