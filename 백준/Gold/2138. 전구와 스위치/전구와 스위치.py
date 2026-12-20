def check_bftoaf(bf, af):
    cnt = 0
    for i in range(0,n-2):
        if bf[i] != af[i]:
            cnt += 1
            for j in range(3):
                bf[i+j] = 1 - bf[i+j]
    if bf[-2] != af[-2]:
        cnt += 1
        bf[-2] = 1 - bf[-2]
        bf[-1] = 1 - bf[-1]

    if bf == af:
        return cnt
    else:
        return 999999


n = int(input())

bf_lst = list(map(int, input()))
bf_lst2 = bf_lst[:]
af_lst = list(map(int, input()))

#0번을 눌러 0번을 변경
bf_lst[0] = 1-bf_lst[0]
bf_lst[1] = 1-bf_lst[1]

cnt1 = check_bftoaf(bf_lst,af_lst) + 1
cnt2 = check_bftoaf(bf_lst2,af_lst)

res = min(cnt1, cnt2)
if res == 999999:
    print(-1)
else:
    print(res)

