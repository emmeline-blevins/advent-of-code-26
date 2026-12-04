import os
import math

print("Advent of Code 2026 - Day 4")

lines = []

with open(os.getcwd() + "\\inputDay4.txt", "r") as input:
    for line in input:
        lines.append(line.strip())

price = 0

for barcode in lines:
    oldprice = price

    if(barcode == '?' * len(barcode)):
        price = price + 1
        continue

    minlength = len(barcode)
    for cut in range(1, len(barcode)):
        truncated = '' 

        fancybarcode = barcode
        for char in range(0, len(barcode)):
            truncated = fancybarcode[:cut] * math.ceil(len(barcode) / cut)
            if(barcode[char] != '?' and truncated[char] != barcode[char] and truncated[char] == '?'):
                fancybarcode = fancybarcode[:char % cut] + barcode[char] + fancybarcode[char % cut + 1:]

        truncated = fancybarcode[:cut] * math.ceil(len(barcode) / cut)

        good = True
        for char in range(len(barcode)):
            if(barcode[char] != '?' and truncated[char] != barcode[char]):
                good = False

        if(good):
            price = price + cut
            break

    if(oldprice == price):
        price = price + len(barcode)

print(price)

print("Part 2")

megabarcode = ''.join(lines)
print(megabarcode)

megaprice = 0

# A little slowish, but it works just like the smaller cases
for cut in range(1, len(megabarcode)):
    truncated = '' 

    fancybarcode = megabarcode
    for char in range(0, len(megabarcode)):
        truncated = fancybarcode[:cut] * math.ceil(len(megabarcode) / cut)
        if(megabarcode[char] != '?' and truncated[char] != megabarcode[char] and truncated[char] == '?'):
            fancybarcode = fancybarcode[:char % cut] + megabarcode[char] + fancybarcode[char % cut + 1:]

    truncated = fancybarcode[:cut] * math.ceil(len(megabarcode) / cut)

    good = True
    for char in range(len(megabarcode)):
        if(megabarcode[char] != '?' and truncated[char] != megabarcode[char]):
            good = False

    if(good):
        megaprice = cut
        break

if(megaprice == 0):
    megaprice = megaprice + len(megabarcode)

print(megaprice)