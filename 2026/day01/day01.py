# Advent of Code 2026 - Day 1
# 
# https://adventofcode.com/2026/day/1


from collections import Counter
import math
 

def part1(data):
    """Solve part 1 of the puzzle"""
    # Implementation here
    top_3 = [x[0] for x in Counter(data).most_common(3)]
    return math.prod(top_3)

def part2(data):
    """Solve part 2 of the puzzle"""
    # Implementation here
    bottom_3 = [x[0] for x in sorted(Counter(data).most_common(), key=lambda x: x[1])[:3]]
    return math.prod(bottom_3)



if __name__ == "__main__":
    # Read input data
    with open("./2026/day01/input.txt", "r") as f:
        data = [int(line.strip()) for line in f.readlines()]
    
    # Solve and print results
    print(f"Part 1: {part1(data)}")
    print(f"Part 2: {part2(data)}")
