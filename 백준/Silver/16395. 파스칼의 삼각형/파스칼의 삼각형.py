n, k = map(int, input().split())

dp = []
for i in range(33):
    temp = [0]*(i+1)
    dp.append(temp)
# print(*dp, sep ="\n" )

for r in range(1,n+1):
    for c in range(1, r+1):
        if c == 1 or c == r:
            dp[r][c] = 1
        else:
            dp[r][c] = dp[r-1][c-1] + dp[r-1][c] 

res = dp[n][k]
print(res)