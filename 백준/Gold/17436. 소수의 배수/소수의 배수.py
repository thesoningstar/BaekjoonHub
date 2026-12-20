def Make_cnt(cur_n, m, n, cnt, idx):
    global total
    if cur_n > m:
        return

    if cnt > 0:
        if cnt % 2 == 1:
            total += m // cur_n
        else:
            total -= m // cur_n
    for i in range(idx, n):
        Make_cnt(cur_n * divisor[i], m, n, cnt + 1, i + 1)


n, m = map(int, input().split())

divisor = list(map(int, input().split()))

total = 0

Make_cnt(1, m, n, 0, 0)

print(total)
