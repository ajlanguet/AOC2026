from pathlib import Path


directory = Path(__file__).parent
input =  (directory / "input.txt").read_text()
lines = input.split(" ")


def press(label, value):
    if label == "bksp":
        return value // 10
    if label == "oct":
        return int(oct(value)[2:])
    if label.startswith("*"):
        return value * int(label[1:])
    if label.startswith("/"):
        return value // int(label[1:])
    if "->" in label:
        old, new = label.split("->")
        return int(str(value).replace(old, new))
    
    digits = label
    return value * 10 ** len(digits) + int(digits)

def day5part1(lines):
    labels = [line.lstrip("[]").rstrip("]") for line in lines]

    reachable = {0}
    for _ in range(3):
        found = set()
        for value in reachable:
            for label in labels:
                found.add(press(label, value))
        
        reachable.update(found)
    
    return sum(reachable)

def day5part2(lines):
    labels = [line.lstrip("[]").rstrip("]") for line in lines]

    reachable = {0}
    frontier = {0}
    while frontier:
        found = set()
        for value in frontier:
            for label in labels:
                result = press(label, value)
                if len(str(result)) > 4 or result in reachable:
                    continue
                found.add(result)
        
        reachable.update(found)
        frontier = found

    return sum(reachable)

print(day5part1(lines))
print(day5part2(lines))