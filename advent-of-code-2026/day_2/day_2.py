if __name__ == "__main__":
    with open("day_2.txt") as f:
        p = f.read()
    
    my_colors = "roygbv"
    my_colors_index = {c: i for i, c in enumerate(my_colors)}

    dist = dict()
    for c in my_colors:
        for d in my_colors:
            dist[(c, d)] = my_colors_index[d] - my_colors_index[c] + (6 if my_colors_index[d] - my_colors_index[c] <= 0 else 0)

    cur = 'r'
    res = 0
    for c in p:
        res += dist[(cur, c)]
        cur = c
        

    print("Part 1:", res)


    p = sorted(p, key=lambda c: my_colors_index[c])
    cnt = {c: p.count(c) for c in my_colors}
    print(cnt)

    cur = 'r'
    res = 0
    stop = len([c for c in my_colors if cnt[c] > 0])
    while stop > 0:
        next_dist_max = max(dist[(cur, c)] for c in my_colors if cnt[c] > 0)
        for c in my_colors:
            if cnt[c] > 0 and dist[(cur, c)] == next_dist_max:
                if cur == c:
                    res += dist[(cur, c)] * cnt[c]
                else:
                    res += dist[(cur, c)] 
                    res += dist[(c, c)] * (cnt[c] - 1)

                cur = c
                cnt[c] = 0
                stop -= 1



    print("Part 2:", res)

