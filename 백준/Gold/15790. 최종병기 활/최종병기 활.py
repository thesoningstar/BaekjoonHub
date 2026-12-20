def lower_bound(mid):
    global m
    for start in range(m):
        cnt = 0
        total = 0

        for i in range(start, start + m):
            idx = i % m
            if cnt + line[idx] >= mid:
                cnt = 0
                total += 1
            else:
                cnt += line[idx]

        if total >= k:
            return True

    return False


n,m,k = map(int,input().split())
l = []
for i in range(m):
    temp = int(input())
    l.append(temp)

line = []

for i in range(1,m):
    temp = l[i] - l[i-1]
    line.append(temp)
line.append(n - l[-1] + l[0])


low = 1
high = n
ans = -1


while low <= high:
    mid = (low + high) // 2
    if lower_bound(mid):
        ans = mid
        low = mid + 1
    else:
        high = mid-1

print(ans)





