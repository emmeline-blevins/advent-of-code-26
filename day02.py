import os

print("Advent of Code 2026 - Day 2")

pattern = ['r','o','y','g','b','v','r','o','y','g','b','v']

program = ''

with open(os.getcwd() + "\\inputDay2.txt", "r") as input:
    for line in input:
        program = line.strip()

x = pattern[1:]

sum = pattern[1:].index(program[0]) + 1

for i in range(len(program) - 1):
    sum = sum + pattern[pattern.index(program[i]) + 1:].index(program[i + 1]) + 1

print(sum)

print("Part 2")

options = {}

for char in pattern[:-6]:
    options[char] = len([i for i in program if i == char])

sum = 0
current = 'r'

while(len([i for i in options.values() if i > 0]) > 0):
    best = 6
    while(best > 0):
        if(options[pattern[pattern.index(current) + best]] > 0):
            sum = sum + best
            options[pattern[pattern.index(current) + best]] = options[pattern[pattern.index(current) + best]] - 1
            current = pattern[pattern.index(current) + best]
            break
        else:
            best = best - 1

print(sum)