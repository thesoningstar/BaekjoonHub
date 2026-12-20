n, e = map(int, input().split())
lst = list(map(int, input().split()))
lst.sort()
cnt = 1
for i in range(1,n):
    if lst[i-1] + e <= lst[i]:
        cnt += 1
print(cnt)

