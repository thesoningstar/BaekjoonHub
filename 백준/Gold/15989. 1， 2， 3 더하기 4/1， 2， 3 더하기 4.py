n = int(input())

dp = [0]*10001

dp[1] = 1
dp[2] = 2
dp[3] = 3

for i in range(4,10001):
    dp[i] = 1 + i//2 + dp[i-3]

for _ in range(n):
    k = int(input())
    print(dp[k])