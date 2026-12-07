from pathlib import Path

with open(Path(__file__).with_name("p1.txt"), "r") as file:
    program = file.read().strip()
    
track = "roygbv"
track2 = "rvbgyo"


def calculate_distance(program: str, track: str) -> int:
    dist = 0
    pos = track.index("r")
    for i in program:
        target = track.index(i)
        steps = (target - pos) % len(track)
        if steps == 0:
            steps = len(track)
        dist += steps
        pos = target
    return dist


#p1    
print("P1: " + str(calculate_distance(program, track)))

#p2
orderedProgram = ""
for i in track2:
    charCount = program.count(i)
    orderedProgram += i * charCount

print("P2: " + str(calculate_distance(orderedProgram, track)))
    