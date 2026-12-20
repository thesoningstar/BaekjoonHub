n = int(input())

low = 1
high = n

ans = 0
while low <= high:
    mid = (low + high) // 2

    if mid**2 > n:
        high = mid - 1
    elif mid**2 < n:
        low  = mid + 1
    else:
        ans = mid
        break

print(ans)