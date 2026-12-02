if __name__ == "__main__":
    with open("day_1.txt") as f:
        nums = f.read()

    nums = [int(x) for x in nums.split()]
    cnt = dict()
    for num in nums:
        if num not in cnt:
            cnt[num] = 0
        cnt[num] += 1

    cnt = sorted(cnt.items(), key=lambda x: x[1], reverse=True)

    res_p1 = 1
    for i in range(3):
        res_p1 *= cnt[i][0]

    res_p2 = 1
    for i in range(3):
        res_p2 *= cnt[-(i+1)][0]

    print(res_p1)
    print(res_p2)

