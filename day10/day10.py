from pathlib import Path
import heapq
import math

def astar(maze, start, end):
    rows, cols = len(maze), len(maze[0])
    open_list = []
    heapq.heappush(open_list, (0, start))
    
    came_from = {}
    g_score = {start: 0}
    f_score = {start: heuristic(start, end)}
    
    while open_list:
        _, current = heapq.heappop(open_list)
        
        if current == end:
            path = []
            while current in came_from:
                path.append(current)
                current = came_from[current]
            return path[::-1]
        
        neighbors = [
            (current[0] + 1, current[1]),
            (current[0] - 1, current[1]),
            (current[0], current[1] + 1),
            (current[0], current[1] - 1)
        ]
        
        for neighbor in neighbors:
            r, c = neighbor
            if 0 <= r < rows and 0 <= c < cols and maze[r][c] == 0:
                tentative_g_score = g_score[current] + 1
                
                if neighbor not in g_score or tentative_g_score < g_score[neighbor]:
                    came_from[neighbor] = current
                    g_score[neighbor] = tentative_g_score
                    f_score[neighbor] = tentative_g_score + heuristic(neighbor, end)
                    if neighbor not in [i[1] for i in open_list]:
                        heapq.heappush(open_list, (f_score[neighbor], neighbor))
    
    return None

def heuristic(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])

def multiAstar(maze, starts, ends):
    rows, cols = len(maze), len(maze[0])
    start = tuple(starts) 
    end = tuple(ends)

    open_list = []
    heapq.heappush(open_list, (multiHeuristic(start, end), start))

    came_from = {}
    g_score = {start: 0}

    while open_list:
        _, current = heapq.heappop(open_list)

        if current == end:
            path = []
            while current in came_from:
                path.append(current)
                current = came_from[current]
            return path[::-1]

        for dr, dc in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
            next_state = []
            for r, c in current:
                nr, nc = r + dr, c + dc
                if 0 <= nr < rows and 0 <= nc < cols and maze[nr][nc] == 0:
                    next_state.append((nr, nc))
                else:
                    next_state.append((r, c))   
            neighbor = tuple(next_state)

            tentative_g_score = g_score[current] + 1

            if neighbor not in g_score or tentative_g_score < g_score[neighbor]:
                came_from[neighbor] = current
                g_score[neighbor] = tentative_g_score
                f_score = tentative_g_score + multiHeuristic(neighbor, end)
                heapq.heappush(open_list, (f_score, neighbor))

    return None

def multiHeuristic(state, end):
    return max(abs(a[0] - b[0]) + abs(a[1] - b[1]) for a, b in zip(state, end))

def createGrid(rows):
    return [list(row) for row in rows]

def prepareGrid(grid):
    startingCoordinates = []
    endCoordinates = []
    
    for idx, row in enumerate(grid):
        for jdx, cell in enumerate(row):
            if cell == "@":
                startingCoordinates.append((idx, jdx))
                grid[idx][jdx] = 0
            elif cell == "S":
                endCoordinates.append((idx, jdx))
                grid[idx][jdx] = 0
            elif cell == "#":
                grid[idx][jdx] = 1
            elif cell == ".":
                grid[idx][jdx] = 0

    return startingCoordinates, endCoordinates, grid

def calculateStepsPerRegion(region):
    startingPoints, endPoints, region = prepareGrid(region)
    sumPerShelter = 0
    for start, end in zip(startingPoints, endPoints):
        sumPerShelter += len(astar(region,start,end))
    return sumPerShelter

def createRegions(rows):
    regions = []
    temp = []
    for r in rows:
        if r.strip() == "":      
            if temp:            
                regions.append(temp)
                temp = []        
        else:
            temp.append(list(r))

    if temp:                     
        regions.append(temp)

    return regions



with open(Path(__file__).with_name("p2.txt"), "r") as file:
    rows = file.read().splitlines()

regions = createRegions(rows)

steps = []
for r in regions:
    grid = createGrid(r)
    steps.append(calculateStepsPerRegion(grid))

print(math.prod(steps))

vals = []
for r in regions:
    grid = createGrid(r)
    startingPoints, endPoints, region = prepareGrid(grid)
    vals.append(len(multiAstar(region,startingPoints,endPoints)))

print(math.prod(vals))
