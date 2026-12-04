# Advent of Code 2026 - Day 1
# 
# https://adventofcode.com/2026/day/1


from collections import Counter
 

def part1(data):
    """Solve part 1 of the puzzle"""
    # Implementation here
    counts = Counter(data)
    print(counts.most_common(3))
    pass

def part2(data):
    """Solve part 2 of the puzzle"""
    # Implementation here
    pass

if __name__ == "__main__":
    # Read input data
    with open("input.txt", "r") as f:
        data = f.read().strip()
    
    # Solve and print results
    print(f"Part 1: {part1(data)}")
    print(f"Part 2: {part2(data)}")
