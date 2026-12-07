from pathlib import Path

with open(Path(__file__).with_name("p1.txt"), "r") as file:
    forest = file.read().strip()

def count_trees(forest: str) -> int:
    forest = forest.splitlines()
    width = len(forest[0])
    height = len(forest)
    x, y = 0, 0
    tree_count = 0
    
    

print(forest.splitlines())
