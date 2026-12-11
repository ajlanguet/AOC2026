import math

def day8part1(input, start, length):
    re_input = input
    final_length = start + length
    index = 0


    while len(re_input) < final_length:
        chunk = re_input[index:index*2 + 1]
        re_input += chunk[::-1]
        index += 1


    return re_input[start-1:final_length-1]


def letter_at(seed, index):
    seed_length = len(seed)
    while index >= seed_length:
        offset = index - seed_length
        step = math.isqrt(2 * offset)
        while step * (step + 1) // 2 <= offset:
            step += 1
        while (step - 1) * step // 2 > offset:
            step -= 1
        block_start = seed_length + (step - 1) * step // 2
        place_in_block = index - block_start
        index = 2 * step - 2 - place_in_block
    return seed[index]

def day8part2(input, start, length):
    start += 100000000000000
    letters = []
    for position in range(start, start + length):
        letters.append(letter_at(input, position - 1))
    return "".join(letters)


print(day8part1("abcde", 60, 8))
print(day8part1("kpscdgjf", 1449, 16))
print(day8part2("abcde", 60, 8))
print(day8part2("kpscdgjf", 1449, 16))