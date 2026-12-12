from pathlib import Path
from collections import deque
import heapq

directory = Path(__file__).parent
text = (directory / "input.txt").read_text()

LEFT, RIGHT, UP, DOWN = "left", "right", "up", "down"
DOORS = (LEFT, RIGHT, UP, DOWN)
EXPANSIONS = 8

def parse_rooms(text):
    lines = text.splitlines()
    rooms = {}
    index = 0
    while index < len(lines):
        if not lines[index].startswith("Room"):
            index += 1
            continue
        name = lines[index].split('"')[1]
        index += 1
        while index < len(lines) and lines[index] == "":
            index += 1
        letters = []
        while index < len(lines) and lines[index] != "":
            letters.append(lines[index])
            index += 1
        while index < len(lines) and lines[index] == "":
            index += 1
        mundane = []
        while index < len(lines) and lines[index] != "":
            mundane.append(lines[index])
            index += 1
        rooms[name] = (letters, mundane)
    return rooms

def door_cells(size):
    middle = size // 2
    return {
        UP: (0, middle),
        DOWN: (size - 1, middle),
        LEFT: (middle, 0),
        RIGHT: (middle, size - 1),
    }

def distances_from(grid, start):
    size = len(grid)
    distances = {start: 0}
    queue = deque([start])
    while queue:
        row, col = queue.popleft()
        for d_row, d_col in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            next_row = row + d_row
            next_col = col + d_col
            next_cell = (next_row, next_col)
            if (
                0 <= next_row < size
                and 0 <= next_col < size
                and grid[next_row][next_col] != "#"
                and next_cell not in distances
            ):
                distances[next_cell] = distances[(row, col)] + 1
                queue.append(next_cell)
    return distances

def mundane_distances(rooms):
    distances = {}
    for name, (_, mundane) in rooms.items():
        doors = door_cells(len(mundane))
        distances[name] = {}
        for start_door, start_cell in doors.items():
            reached = distances_from(mundane, start_cell)
            for end_door, end_cell in doors.items():
                if start_door != end_door and end_cell in reached:
                    distances[name][(start_door, end_door)] = reached[end_cell]
    return distances

def outer_door(size, door):
    middle = size // 2
    if door == LEFT:
        return (middle, 0, LEFT)
    if door == RIGHT:
        return (middle, size - 1, RIGHT)
    if door == UP:
        return (0, middle, UP)
    return (size - 1, middle, DOWN)

def expand_once(rooms, previous):
    expanded = {}
    for name, (letters, _) in rooms.items():
        size = len(letters)

        def crossings(row, col, door):
            room_name = letters[row][col]
            for other_door in DOORS:
                weight = previous[room_name].get((door, other_door))
                if other_door != door and weight is not None:
                    yield (row, col, other_door), weight
            if door == RIGHT and col + 1 < size:
                yield (row, col + 1, LEFT), 1
            elif door == LEFT and col > 0:
                yield (row, col - 1, RIGHT), 1
            elif door == DOWN and row + 1 < size:
                yield (row + 1, col, UP), 1
            elif door == UP and row > 0:
                yield (row - 1, col, DOWN), 1

        def shortest(start):
            best = {start: 0}
            queue = [(0, start)]
            while queue:
                cost, node = heapq.heappop(queue)
                if cost != best.get(node):
                    continue
                row, col, door = node
                for next_node, weight in crossings(row, col, door):
                    next_cost = cost + weight
                    if next_cost < best.get(next_node, float("inf")):
                        best[next_node] = next_cost
                        heapq.heappush(queue, (next_cost, next_node))
            return best

        expanded[name] = {}
        for start_door in DOORS:
            best = shortest(outer_door(size, start_door))
            for end_door in DOORS:
                end = outer_door(size, end_door)
                if start_door != end_door and end in best:
                    expanded[name][(start_door, end_door)] = best[end]
    return expanded

def day12part1(text):
    rooms = parse_rooms(text)
    distances = mundane_distances(rooms)
    for _ in range(EXPANSIONS + 1):
        distances = expand_once(rooms, distances)
    return distances["T"][(LEFT, RIGHT)]

print(day12part1(text))
