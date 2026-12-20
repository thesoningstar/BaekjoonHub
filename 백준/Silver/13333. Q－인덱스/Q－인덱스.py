n = int(input())
lst = list(map(int, input().split()))
big  = max(lst)
res = 0
for k in range(big+1):
    cnt = 0
    for j in lst:
        if k <= j:
            cnt += 1

    if k <= cnt:
        res = k
print(res)