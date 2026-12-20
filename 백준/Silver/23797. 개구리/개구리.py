s = input()
k_cnt = 0
p_cnt = 0
for i in s:
    if i == "K":
        k_cnt += 1
        if p_cnt > 0:
            p_cnt -=1
    else:
        p_cnt += 1
        if k_cnt > 0:
            k_cnt -= 1

    # print(k_cnt,p_cnt)
print(p_cnt + k_cnt)

