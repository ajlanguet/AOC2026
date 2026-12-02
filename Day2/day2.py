from pathlib import Path
from collections import Counter

directory = Path(__file__).parent
input =  (directory / "input.txt").read_text()
board = "roygbv"

def day2part1(input):
    start = end = 0
    distance = 0

    for ch in input:
        end = board.index(ch)

        if end <= start:
            distance += (len(board) - start) + end 
        
        else:
            distance += end - start
        
        start = end
        
    return distance

print(day2part1(input))

def day2part2(input):
    weighted_board = "rvbgyo"
    valueDict = Counter(input)
    efficiency_sort = ""

    for ch in weighted_board:
        efficiency_sort += ch * valueDict[ch]
   
    return day2part1(efficiency_sort)

print(day2part2(input))
    