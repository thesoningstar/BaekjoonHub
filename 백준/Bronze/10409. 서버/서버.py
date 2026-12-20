n, t = map(int, input().split())
lst = list(map(int, input().split()))

total = 0
cnt = 0

for i in range(n):
    total += lst[i]
    if total > t :
        break
    cnt += 1
print(cnt)