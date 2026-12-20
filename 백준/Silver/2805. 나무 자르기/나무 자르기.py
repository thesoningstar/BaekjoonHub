n, m = map(int,input().split())
l = list(map(int,input().split()))

#칼날의 높이
high = max(l)
low = 0
ans = 0
while low <= high:
    mid = (low + high) // 2
    cnt = 0
    for i in l:
        temp = i - mid
        if temp < 0 : continue
        cnt += temp
    #잘린 나무의 길이가 m보다 크거나 같다면
    if cnt >= m:
        ans = mid
        low = mid + 1
    elif cnt < m:
        high = mid - 1

print(ans)

