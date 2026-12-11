from pathlib import Path

directory = Path(__file__).parent
input =  (directory / "input.txt").read_text()
lines = input.splitlines()
matrix = [list(line) for line in lines]

connects = {
    "F": ("down", "right"),
    "7": ("down", "left"),
    "L": ("up", "right"),
    "J": ("up", "left"),
    "-": ("left", "right"),
    "|": ("up", "down"),
}
opposite = {"up": "down", "down": "up", "left": "right", "right": "left"}
step = {"up": (-1, 0), "down": (1, 0), "left": (0, -1), "right": (0, 1)}
letter_for = {}
for letter, pair in connects.items():
    letter_for[frozenset(pair)] = letter
base_time = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}

def copy_grid(grid):
    return [row[:] for row in grid]

def day9part1(grid):
    grid = copy_grid(grid)
    m = len(grid)
    n = len(grid[0])

    def neighbor(i, j, direction):
        di, dj = step[direction]
        ni, nj = i + di, j + dj
        if ni < 0 or nj < 0 or ni >= m or nj >= n:
            return None
        return grid[ni][nj]

    def deduce(i, j):
        forced = set()
        impossible = set()
        for direction in step:
            tile = neighbor(i, j, direction)
            if tile is None or tile == "#":
                impossible.add(direction)
            elif tile in connects and opposite[direction] in connects[tile]:
                forced.add(direction)
            elif tile in connects:
                impossible.add(direction)
        if len(forced) == 2:
            return letter_for[frozenset(forced)]
        if len(impossible) == 2:
            return letter_for[frozenset(step) - impossible]
        return None

    changed = True
    while changed:
        changed = False
        for i in range(m):
            for j in range(n):
                if grid[i][j] != ".":
                    continue
                letter = deduce(i, j)
                if letter is not None:
                    grid[i][j] = letter
                    changed = True

    total = 0
    for i in range(m):
        for j in range(n):
            if grid[i][j] in base_time:
                total += base_time[grid[i][j]] * (1 + i + 1000 * j)
    return total

def day9part2(grid):
    grid = copy_grid(grid)
    m = len(grid)
    n = len(grid[0])
    possible = {}
    for i in range(m):
        for j in range(n):
            tile = grid[i][j]
            if tile == "#":
                possible[(i, j)] = set()
            elif tile == ".":
                possible[(i, j)] = set(step)
            else:
                possible[(i, j)] = set(connects[tile])

    def move(i, j, direction):
        di, dj = step[direction]
        return i + di, j + dj

    changed = True
    while changed:
        changed = False
        for (i, j), directions in list(possible.items()):
            if len(directions) <= 2:
                continue
            still = set()
            forced = set()
            for direction in directions:
                ni, nj = move(i, j, direction)
                neighbor = possible.get((ni, nj))
                if neighbor is None or opposite[direction] not in neighbor:
                    continue
                still.add(direction)
                if len(neighbor) == 2:
                    forced.add(direction)
            if len(forced) == 2:
                still = forced
            elif len(forced) == 1 and len(still) > 2:
                direction = next(iter(forced))
                fi, fj = move(i, j, direction)
                bi, bj = i, j
                while len(possible[(fi, fj)]) == 2:
                    back = next(name for name in possible[(fi, fj)] if move(fi, fj, name) == (bi, bj))
                    forward = next(iter(possible[(fi, fj)] - {back}))
                    bi, bj = fi, fj
                    fi, fj = move(fi, fj, forward)
                for name in list(still):
                    if move(i, j, name) == (fi, fj):
                        still.remove(name)
            if still != directions:
                possible[(i, j)] = still
                changed = True

    total = 0
    for (i, j), directions in possible.items():
        letter = letter_for.get(frozenset(directions))
        if letter is not None:
            total += base_time[letter] * (1 + i + 1000 * j)
    return total

print(day9part1(matrix))
print(day9part2(matrix))