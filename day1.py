import os
import math

print("Advent of Code 2026 - Day 1")

data = []

with open(os.getcwd() + "\\inputDay1.txt", "r") as input:
    for line in input:
        data = data + line[:-1]

#