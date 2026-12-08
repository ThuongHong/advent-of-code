def parse(lines):
    seed = lines[0].split()[1].strip()
    password_start = int(lines[1].split(':')[1].strip())
    password_len = int(lines[2].split(':')[1].strip())

    return seed, password_start, password_len


def part_1(lines):
    seed, password_start, password_len = parse(lines)

    cur = list(seed)
    i = 0
    while True:
        print('Iteration:', i, 'Current:', cur)
        if len(cur) < password_start + password_len:
            reverse = cur[i:2*i+1][::-1]
            cur.extend(reverse)
            i += 1
        else: 
            break

    cur = ''.join(cur)
    res = cur[password_start-1:password_start+password_len-1]

    print("Part 1:", res)
    
    return


if __name__ == "__main__":
    with open("day_8.txt") as f:
        lines = f.readlines()


    part_1(lines)
    