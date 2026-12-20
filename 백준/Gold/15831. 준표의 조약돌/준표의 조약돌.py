n, b, w = map(int, input().split())
lst = list(input())

ans_l = [0]
w_cnt, b_cnt = 0, 0
r = 0
l = -1
while r < n:
    if b_cnt <= b:
        if lst[r] == "W":
            w_cnt += 1
        else:
            b_cnt += 1
        r += 1
    else:
        l += 1
        if lst[l] == "W":
            w_cnt -= 1
        else:
            b_cnt -= 1
    if w_cnt >= w and b_cnt <= b:
        ans_l.append(w_cnt + b_cnt)





res = max(ans_l)
print(res)
