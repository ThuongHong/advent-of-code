if __name__ == "__main__":
    with open("day_3.txt") as f:
        mat = f.readlines()
    
    mat = [line.strip() for line in mat]

    # Part 1
    cnt = 0
    for i in range(len(mat) - 1):
        for j in range(len(mat[0]) - 1):
            if mat[i][j] == '#':
                for k in range(j + 1, len(mat[0])):
                    if i + k - j < len(mat):
                        if mat[i][j] == mat[i][k] == mat[i + k - j][j] == mat[i + k - j][k]:
                            cnt += 1
    
    print("Part 1:",cnt)
    
    # Part 2
    pts = dict()
    for i in range(len(mat)):
        for j in range(len(mat[0])):
            if mat[i][j] == '#':
                pts[(i, j)] = True
    
    cnt = set()
    for (a1, a2) in pts.keys():
        for (b1, b2) in pts.keys():
            if (a1, a2) == (b1, b2):
                continue
            dx, dy = b1 - a1, b2 - a2

            for px, py in [(-dy, dx), (dy, -dx)]:
                cx, cy = a1 + px, a2 + py
                bx, by = b1 + px, b2 + py

                if (cx, cy) in pts and (bx, by) in pts:
                    square = sorted([(a1, a2), (b1, b2), (bx, by), (cx, cy)])
                    cnt.add(tuple(square))

    print("Part 2:", len(cnt))
