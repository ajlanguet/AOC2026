from pathlib import Path
from collections import deque


directory = Path(__file__).parent
input =  (directory / "input.txt").read_text()
lines = input.splitlines()

def distances(graph, start):
    dist = {start: 0}
    frontier = deque([start])
    while frontier:
        light = frontier.popleft()
        for neighbor in graph[light]:
            if neighbor not in dist:
                dist[neighbor] = dist[light] + 1
                frontier.append(neighbor)
    
    return dist

def build_graph(lines):
    graph = {}
    for line in lines:
        left, right = line.split("-")
        light = int(left)
        for other in right.split(","):
            other = int(other)
            graph.setdefault(light, set()).add(other)
            graph.setdefault(other, set()).add(light)
    return graph

def day6part1(lines):
    graph = build_graph(lines)

    side = int(len(graph) ** 0.5)
    corners = [light for light, neighbors in graph.items() if len(neighbors) == 2]
    walks = [distances(graph, corner) for corner in corners]
    target = side - 1

    for light in graph:
        if all(walk[light] == target for walk in walks):
            return light

def day6part2(lines):
    graph = build_graph(lines)
    side = int(len(graph) ** 0.5)
    span = side - 1
    corners = [light for light, neighbors in graph.items() if len(neighbors) == 2]

    from_first = distances(graph, corners[0])
    adjacent = next(corner for corner in corners if from_first[corner] == span)
    from_second = distances(graph, adjacent)

    positions = {}
    for light in graph:
        dA = from_first[light]
        dB = from_second[light]
        row = (dA + dB - span) // 2
        col = (dA - dB + span) // 2
        positions[light] = (row, col)

    pins = [(1, 47, 30), (2, 29, 59), (3, 56, 35)]
    for swap in (False, True):
        for sign_x in (1, -1):
            for sign_y in (1, -1):
                def orient(light):
                    x, y = positions[light]
                    if swap:
                        x, y = y, x
                    return sign_x * x, sign_y * y

                x1, y1 = orient(pins[0][0])
                shift_x = pins[0][1] - x1
                shift_y = pins[0][2] - y1
                matched = True
                for light, pin_x, pin_y in pins:
                    x, y = orient(light)
                    if x + shift_x != pin_x or y + shift_y != pin_y:
                        matched = False
                        break
                if matched:
                    x, y = orient(2026)
                    return f"{x + shift_x},{y + shift_y}"


print(day6part1(lines))
print(day6part2(lines))