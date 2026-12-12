from pathlib import Path

directory = Path(__file__).parent
input =  (directory / "input.txt").read_text()
lines = input.splitlines()

def day11part1(lines):
    acc = 2026
    for line in lines:
        parts = line.split(" ")
        if len(parts) == 9:
            if parts[7] == ">":
                if acc > int(parts[8]):
                    if parts[3] == "-":
                        acc = int(parts[2]) - acc
                    elif parts[3] == "+":
                        acc += int(parts[4])
            elif parts[7] == "<":
                if acc < int(parts[8]):
                    if parts[3] == "-":
                        acc = int(parts[2]) - acc
                    elif parts[3] == "+":
                        acc += int(parts[4])
        else:
            if parts[3] == "-":
                acc = int(parts[2]) - acc
            elif parts[3] == "+":
                acc += int(parts[4])
    return acc

def overlap(lo, hi, low, high):
    if low is not None:
        lo = max(lo, low)
    if high is not None:
        hi = min(hi, high)
    if lo <= hi:
        return (lo, hi)

def merge(ranges):
    merged = []
    for lo, hi in sorted(ranges):
        if merged and lo <= merged[-1][1] + 1:
            merged[-1][1] = max(merged[-1][1], hi)
        else:
            merged.append([lo, hi])
    return [tuple(item) for item in merged]

def undo(parts, lo, hi):
    if parts[3] == "+":
        changed = (lo - int(parts[4]), hi - int(parts[4]))
    else: 
        changed = (int(parts[2]) - hi, int(parts[2]) - lo)

    if len(parts) != 9:
        return [changed]

    limit = int(parts[8])
    if parts[7] == "<":
        skipped = overlap(lo, hi, limit, None)
        ran = overlap(changed[0], changed[1], None, limit - 1)
    else:
        skipped = overlap(lo, hi, None, limit)
        ran = overlap(changed[0], changed[1], limit + 1, None)
    return [item for item in (skipped, ran) if item]

def day11part2(lines):
    ranges = [(2026, 2026)]
    for line in reversed(lines):
        parts = line.split(" ")
        ranges = merge(
            piece
            for lo, hi in ranges
            for piece in undo(parts, lo, hi)
        )
    return sum(hi - lo + 1 for lo, hi in ranges)

print(day11part1(lines))
print(day11part2(lines))