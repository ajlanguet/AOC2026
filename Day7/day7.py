from pathlib import Path
from collections import deque
from math import gcd


directory = Path(__file__).parent
input =  (directory / "input.txt").read_text()
lines = input.splitlines()

def day7part1(lines):
    points = {}
    rules = {}
    for line in lines:
        words = line.split(" ")
        name = words[0]
        if "at" in words:
            x, y = words[3].split(",")
            points[name] = (int(x), int(y))
        elif "from" in words:
            dx, dy = words[2].split(",")
            rules[name] = ("from", words[4], int(dx), int(dy))
        else:
            rules[name] = ("between", words[3], words[5])

    while "SHOVEL" not in points:
        for name, rule in rules.items():
            if name in points:
                continue
            if rule[0] == "from" and rule[1] in points:
                x, y = points[rule[1]]
                points[name] = (x + rule[2], y + rule[3])
            if rule[0] == "between" and rule[1] in points and rule[2] in points:
                x1, y1 = points[rule[1]]
                x2, y2 = points[rule[2]]
                points[name] = ((x1+x2)//2, (y1+y2)//2)

    return points["SHOVEL"]

def day7part2(lines):
    equations = []
    for line in lines:
        words = line.split(" ")
        name = words[0]
        if words[2] == "at":
            x, y = words[3].split(",")
            equations.append(({name: 1}, int(x), int(y)))
        elif "from" in words:
            dx, dy = words[2].split(",")
            equations.append(({name: 1, words[4]: -1}, int(dx), int(dy)))
        else:
            equations.append(({name: 2, words[3]: -1, words[5]: -1}, 0, 0))

    names = sorted({name for coeffs, _, _ in equations for name in coeffs})
    column = {name: i for i, name in enumerate(names)}
    width = len(names)
    rows = []
    for coeffs, cx, cy in equations:
        row = [0] * width
        for name, coef in coeffs.items():
            row[column[name]] = coef
        rows.append(row + [cx, cy])

    pivot_row = 0
    for col in range(width):
        selected = None
        for i in range(pivot_row, len(rows)):
            if rows[i][col] != 0:
                selected = i
                break
        if selected is None:
            continue
        rows[pivot_row], rows[selected] = rows[selected], rows[pivot_row]
        pivot = rows[pivot_row][col]
        for i in range(len(rows)):
            if i == pivot_row or rows[i][col] == 0:
                continue
            factor = rows[i][col]
            g = gcd(pivot, factor)
            mul_row = pivot // g
            mul_pivot = factor // g
            new_row = [
                mul_row * rows[i][j] - mul_pivot * rows[pivot_row][j]
                for j in range(width + 2)
            ]
            g2 = 0
            for value in new_row:
                g2 = gcd(g2, value)
            if g2 > 1:
                new_row = [value // g2 for value in new_row]
            rows[i] = new_row
        pivot_row += 1

    x_col = column["X"]
    for row in rows:
        if row[x_col] != 0 and all(row[j] == 0 for j in range(width) if j != x_col):
            return (row[width] // row[x_col], row[width + 1] // row[x_col])

print(day7part1(lines))
print(day7part2(lines))