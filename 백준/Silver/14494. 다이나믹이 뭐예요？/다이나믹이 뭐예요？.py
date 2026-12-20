dp = []

for i in range(1200):
    dp.append([0]*1200)

dp[1][1] = 1

n,m = map(int,input().split())

for i in range(1,n+1):
    for j in range(1,m+1):
        if i == 1 and j == 1:
            continue
        dp[i][j] = (dp[i-1][j] + dp[i][j-1] + dp[i-1][j-1])%1000000007

print(dp[n][m])