import os
import statistics

print("Advent of Code 2026 - Day 1")

data = []

with open(os.getcwd() + "\\inputDay1.txt", "r") as input:
    for line in input:
        data = data + [line[:-1]]

numbers = []

for number in data:
    numbers = numbers + [int(number)]

x = statistics.mode(numbers)

numbers = [i for i in numbers if i != x]

y = statistics.mode(numbers)

numbers = [i for i in numbers if i != y]

z = statistics.mode(numbers)

print(x*y*z)

print("Part 2")

numbers = []

for number in data:
    if len(numbers) == 0 or number not in list(map(lambda num: num[0], numbers)):
        numbers = numbers + [[number, [i for i in data if i == number]]]

vals = sorted(numbers, key=lambda num: len(num[1]))
print(int(vals[0][0]) * int(vals[1][0]) * int(vals[2][0]))
