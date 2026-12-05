if __name__ == "__main__":
    with open("day_4.txt") as f:
        lines = f.readlines()

    lines = [line.strip() for line in lines]

    # Part 1
    res = 0
    for line in lines:
        for k in range(1, len(line) + 1):
            required = ['?'] * k
            flag = True

            for i in range(len(line)):
                if required[i % k] == '?':
                    required[i % k] = line[i]
                elif required[i % k] != line[i] and line[i] != '?':
                    flag = False
                    break

            if flag: 
                res += k
                break

    print("Part 1:", res)

    # Part 2
    line = ''.join(lines)
    res = 0
    for k in range(1, len(line) + 1):
        required = ['?'] * k
        flag = True

        for i in range(len(line)):
            if required[i % k] == '?':
                required[i % k] = line[i]
            elif required[i % k] != line[i] and line[i] != '?':
                flag = False
                break

        if flag: 
            res += k
            break

    print("Part 2:", res)