n, k = map(int, input().split())
lst = list(map(int, input().split()))
cnt = 0
a,b = 0, 0
for i in range(n):
    for j in range(n-1-i):
        if lst[j] > lst[j+1]:
            lst[j],lst[j+1] = lst[j+1],lst[j]
            cnt += 1
            if cnt == k :
                a,b = lst[j],lst[j+1]
if cnt < k :
    print(-1)
else:
    print(a,b)
