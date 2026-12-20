dp = [0]*1000001
a, k = map(int, input().split())

for i in range(0,a):
    dp[i] = 999999999
dp[a] = 0

for i in range(a+1, k+1):
    if i % 2 == 0:
        dp[i] = min(dp[i-1], dp[i//2])+1
    else:
        dp[i] = dp[i-1] + 1
print(dp[k])