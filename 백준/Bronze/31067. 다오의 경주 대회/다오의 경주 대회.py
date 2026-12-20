n, k = map(int,input().split())

track = list(map(int,input().split()))

cnt = 0
for i in range(1,n):
    if track[i-1] >= track[i]:
        track[i] += k
        cnt += 1

f = False
for i in range(1,n):
    if track[i-1] >= track[i]:
        f = True
if f:
    print(-1)
else:
    print(cnt)