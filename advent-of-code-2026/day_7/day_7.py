import re


def parse(lines):
    pattern_1 = re.compile(r"(\w+) is at (\d+),(\d+)")
    pattern_2 = re.compile(r"(\w+) is ([+-]\d+),([+-]\d+) from (\w+)")
    pattern_3 = re.compile(r"(\w+) is between (\w+) and (\w+)")

    instructions = dict()

    for line in lines:
        line = line.strip()
        if m := pattern_1.match(line):
            instructions[m.group(1)] = (int(m.group(2)), int(m.group(3)))
        elif m := pattern_2.match(line):
            instructions[m.group(1)] = ("from", int(m.group(2)), int(m.group(3)), m.group(4))
        elif m := pattern_3.match(line):
            instructions[m.group(1)] = ("between", m.group(2), m.group(3))

    return instructions


def solve(instructions, target):
    if target not in instructions:
        return None

    if len(instructions[target]) == 2:
        coor = (instructions[target][0], instructions[target][1])
        return coor

    instruction = instructions[target][0]

    if instruction == "between":
        a, b = instructions[target][1], instructions[target][2]
        coor1 = solve(instructions, a)
        coor2 = solve(instructions, b)
        coor = ((coor1[0] + coor2[0]) // 2, (coor1[1] + coor2[1]) // 2)
    else:
        c = instructions[target][-1]
        x, y = int(instructions[target][1]), int(instructions[target][2])
        coor1 = solve(instructions, c)
        coor = (coor1[0] + x, coor1[1] + y)

    return coor
    

def part_1(lines):
    instructions = parse(lines)

    res = solve(instructions, "SHOVEL")

    print("Part 1:", res)

if __name__ == "__main__":
    with open("day_7.txt") as f:
        lines = f.readlines()


    part_1(lines)
    