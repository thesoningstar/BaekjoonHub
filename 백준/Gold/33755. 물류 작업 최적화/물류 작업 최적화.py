#현재 물량은 산다 투입한다 ?
#안한다 ?

n = int(input())
lst = list(map(int, input().split()))
left_dp = [0]*(n+1)

left_dp[0] = lst[0]
for i in range(1, n):
    left_dp[i] = max(left_dp[i-1] + lst[i], lst[i])

right_dp = [0]*(n+1)
right_dp[n-1] = lst[n-1]
for i in range(n-1-1,-1,-1):
    right_dp[i] = max(right_dp[i+1] + lst[i], lst[i])

res = []
for i in range(n):
    temp = left_dp[i] + right_dp[i] - lst[i]
    res.append(temp)
print(*res)