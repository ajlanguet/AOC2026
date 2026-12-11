from pathlib import Path
from collections import deque
import heapq

directory = Path(__file__).parent
input =  (directory / "input.txt").read_text()
lines = input.splitlines()

def seperate_matrics(lines):
    matrices = {}
    matrix = []
    region = 1
    for line in lines:
        if line == "":
            matrices.setdefault(region, []).append(matrix)
            matrix = []
            region += 1
        else:
            matrix.append(list(line))
    if matrix: 
        matrices.setdefault(region, []).append(matrix)

    return matrices

def graph_creator(matrix, last_pos, new_pos, height):
    outer_graph = []

    for i in range(1, height-1):
        inner_graph = []
        for j in range(last_pos + 1, new_pos):
            inner_graph.append(matrix[i][j])
        outer_graph.append(inner_graph)

    return outer_graph


def breakup_graphs(matrix):
    refined_matrices = []
    m = len(matrix)
    n = len(matrix[0])
    last_crystal = 0 
    for crystal_finder in range(1,n):
        column = [row[crystal_finder] for row in matrix]
        if set(column) == {"#"}:
            new_graph = graph_creator(matrix, last_crystal, crystal_finder, m)
            last_crystal = crystal_finder
            refined_matrices.append(new_graph)
        
    return refined_matrices

def bfs(matrix):
    visited = set()
    queue = deque([(0, 0, 0)])
    while queue:
        x, y, steps = queue.popleft()
        if matrix[x][y] == "S":
            return steps
        visited.add((x, y))
        for dx, dy in [(0, 1), (1, 0), (0, -1), (-1, 0)]:
            nx, ny = x + dx, y + dy
            if 0 <= nx < len(matrix) and 0 <= ny < len(matrix[0]) and matrix[nx][ny] != "#" and (nx, ny) not in visited:
                queue.append((nx, ny, steps + 1))
    return 0

def day10part1(lines):
    matrices = seperate_matrics(lines)
    refined_matrices = {}
    region_results = {}
    for region, matrix_region in matrices.items():
        for matrix in matrix_region:
            refined_matrices.setdefault(region, []).extend(breakup_graphs(matrix))
    
    for region, matrices in refined_matrices.items():
        for matrix in matrices:
            region_results[region] = region_results.get(region, 0) + bfs(matrix)
    
    total = 1
    for region, result in region_results.items():
        print(region, result)
        total *= result

    return total

def shelter_distances(matrix):
    distances = {}
    queue = deque()
    for x, row in enumerate(matrix):
        for y, cell in enumerate(row):
            if cell == "S":
                distances[(x, y)] = 0
                queue.append((x, y))
    while queue:
        x, y = queue.popleft()
        for dx, dy in [(0, 1), (1, 0), (0, -1), (-1, 0)]:
            nx, ny = x + dx, y + dy
            if 0 <= nx < len(matrix) and 0 <= ny < len(matrix[0]) and matrix[nx][ny] != "#" and (nx, ny) not in distances:
                distances[(nx, ny)] = distances[(x, y)] + 1
                queue.append((nx, ny))
    return distances

def broadcast(matrix, robots, dx, dy):
    goals = []
    for x, y in robots:
        nx, ny = x + dx, y + dy
        if 0 <= nx < len(matrix) and 0 <= ny < len(matrix[0]) and matrix[nx][ny] != "#":
            goals.append((nx, ny))
        else:
            goals.append((x, y))
    landed = []
    for robot, goal in zip(robots, goals):
        if goals.count(goal) == 1:
            landed.append(goal)
        else:
            landed.append(robot)
    return tuple(sorted(landed))

def fewest_broadcasts(matrix):
    robots = tuple(sorted(
        (x, y)
        for x, row in enumerate(matrix)
        for y, cell in enumerate(row)
        if cell == "@"
    ))
    distances = shelter_distances(matrix)
    queue = [(max(distances[robot] for robot in robots), 0, robots)]
    best = {robots: 0}
    while queue:
        _, steps, robots = heapq.heappop(queue)
        if steps > best[robots]:
            continue
        if all(matrix[x][y] == "S" for x, y in robots):
            return steps
        for dx, dy in [(0, 1), (1, 0), (0, -1), (-1, 0)]:
            nxt = broadcast(matrix, robots, dx, dy)
            nxt_steps = steps + 1
            if nxt_steps < best.get(nxt, float("inf")):
                best[nxt] = nxt_steps
                remaining = max(distances[robot] for robot in nxt)
                heapq.heappush(queue, (nxt_steps + remaining, nxt_steps, nxt))

def day10part2(lines):
    matrices = seperate_matrics(lines)
    total = 1
    for region, matrix_region in matrices.items():
        for matrix in matrix_region:
            result = fewest_broadcasts(matrix)
            print(region, result)
            total *= result
    return total


print(day10part1(lines))
print(day10part2(lines))