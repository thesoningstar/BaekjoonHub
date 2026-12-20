while True:
    lst = list(map(int, input().split()))
    if len(lst) == 1:
        break
    cnt = 0
    for i in range(len(lst)):
        for j in range(i+1, len(lst)):
            if lst[i]*2 == lst[j] or lst[j]*2 == lst[i]:
                cnt += 1
    print(cnt)