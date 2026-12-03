import os

print("Advent of Code 2026 - Day 3")

lines = []

with open(os.getcwd() + "\\inputDay3.txt", "r") as input:
    for line in input:
        lines.append(line.strip())

squares = 0

for y in range(len(lines) - 1):
    for x in range(len(lines[y]) - 1):
        if(lines[y][x] == '#'):
            for side in range(1, min(len(lines) - y, len(lines[y]) - x)):
                if(lines[y + side][x] == '#' and lines[y + side][x + side] == '#' and lines[y][x + side] == '#'):
                    squares = squares + 1

print(squares)

print("Part 2")

squares = 0

for y in range(len(lines) - 1):
    for x in range(len(lines[y]) - 1):
        if(lines[y][x] == '#'):
            for side in range(1, min(len(lines), len(lines[y]))):
                for rotation in range(0, side):
                    # beware Python negative index wraparound!
                    if(-1 < x + side - rotation < len(lines[y]) and -1 < x + side - (rotation * 2) < len(lines[y]) and -1 < x - rotation < len(lines[y]) and
                        -1 < y + rotation < len(lines) and -1 < y + side < len(lines) and -1 < y + side - rotation < len(lines)):
                        if(lines[y + rotation][x + side - rotation] == '#' and lines[y + side][x + side - (rotation * 2)] == '#' and lines[y + side - rotation][x - rotation] == '#'):
                            squares = squares + 1

print(squares)