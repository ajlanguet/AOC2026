from pathlib import Path


directory = Path(__file__).parent
input =  (directory / "input.txt").read_text()
lines = input.splitlines()
matrix = [list(line) for line in lines]

def day3part1(matrix):
    rowlen = len(matrix)
    collen = len(matrix[0])
    seen = set()
    squares = set()

    for row in range(rowlen):
        for col in range(collen):
            if matrix[row][col] == '#':
                seen.add((row, col))
            

    for row in range(rowlen):
        for col in range(collen):
            for d in range(1,rowlen):
                if (row, col) in seen and (row + d, col) in seen and (row, col + d) in seen and (row + d, col + d) in seen:
                    squares.add(((row,col), (row + d, col), (row, col + d), (row + d, col + d)))
    
    return len(squares)

def day3part2(matrix):
    rowlen = len(matrix)
    collen = len(matrix[0])
    seen = set()
    squares = set()


    for row in range(rowlen):
        for col in range(collen):
            if matrix[row][col] == '#':
                seen.add((row, col))

    trees = list(seen)
    num_trees = len(trees)

    for i in range(num_trees):
        for j in range(i + 1, num_trees):
            p1 = trees[i]
            p2 = trees[j]
            dx = p2[0] - p1[0]
            dy = p2[1] - p1[1]
            p3 = (p2[0] - dy, p2[1] + dx)
            p4 = (p1[0] - dy, p1[1] + dx)
            if p3 in seen and p4 in seen:
                corners = tuple(sorted((p1, p2, p3, p4)))
                squares.add(corners)
            p3 = (p2[0] + dy, p2[1] - dx)
            p4 = (p1[0] + dy, p1[1] - dx)
            if p3 in seen and p4 in seen:
                corners = tuple(sorted((p1, p2, p3, p4)))
                squares.add(corners)

    
    return len(squares)


print(day3part1(matrix))
print(day3part2(matrix))