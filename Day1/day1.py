from pathlib import Path



directory = Path(__file__).parent
input =  (directory / "input.txt").read_text()
lines = input.splitlines()


def day1part1(lines):
    gizmos = {}

    for gizmo in lines:
        gizmos[gizmo] = gizmos.get(gizmo, 0) + 1


    list_gizmos = [(key, value) for key, value in gizmos.items()]

    list_gizmos.sort(key = lambda x: -x[1])

    return int(list_gizmos[0][0])* int(list_gizmos[1][0]) * int(list_gizmos[2][0])


def day1part2(lines):
    gizmos = {}

    for gizmo in lines:
        gizmos[gizmo] = gizmos.get(gizmo, 0) + 1


    list_gizmos = [(key, value) for key, value in gizmos.items()]

    list_gizmos.sort(key = lambda x: x[1])

    return int(list_gizmos[0][0])* int(list_gizmos[1][0]) * int(list_gizmos[2][0])

print(day1part1(lines))
print(day1part2(lines))