dp = []

n = int(input())

for i in range(n):
    temp = list(map(int,input().split()))
    dp.append(temp)

for i in range(1,n):
    for j in range(i+1):
        if j == 0:
            dp[i][j] += dp[i-1][j]
        elif j == i:
            dp[i][j] += dp[i-1][j-1]
        else:
            dp[i][j] += max(dp[i-1][j-1],dp[i-1][j])
big = 0


for i in range(n):
    big = max(big, dp[n-1][i])

print(big)