from pathlib import Path


directory = Path(__file__).parent
input =  (directory / "input.txt").read_text()
lines = input.splitlines()

def validBarcode(line, length):

    for offset in range(length):
        pile = line[offset::length]

        unique_colors = set(pile) - {"?"}

        if len(unique_colors) > 1:
            return False
    
    return True

def day4part1(lines):
    counts = []
    for line in lines:
        for length in range(1,len(line) + 1):
            if validBarcode(line, length):
                counts.append(length)
                break
    
    return sum(counts)

def day4part2(lines):
    bigline = ""
    for line in lines:
        bigline += line
    
    return day4part1([bigline])

print(day4part1(lines))
print(day4part2(lines))