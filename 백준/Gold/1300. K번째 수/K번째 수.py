n = int(input())
k = int(input())


start = 1
end = n*n
ans = 0

# k 번째의 수열을 찾기 위한 방법.
# 이분 탐색 알고리즘을 이용하여 값의 범위를 찾아낸다.
# 각 행의 최소의 값을 찾는 방법을 생각해보고

mid = 0
while start <= end:
    mid = (start + end)//2
    sum  = 0
    for i in range(1,n+1):
        sum += min(mid//i,n)
    
    if sum >= k:
        ans = mid
        end = mid-1
    elif sum < k:
        start = mid+1
        
print(ans)