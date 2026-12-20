def to_decimal(k):
    s = 0
    for i in range(len(k)):
        if k[-1-i] == "1":
            s += 1<<i
    return s

n = int(input())

l = [input().split() for i in range(n)]
dp = [[""]*n for i in range(n)]
dp[0][0] = l[0][0]

for i in range(n):
    for j in range(n):
        if i == 0 and j == 0: continue
        if i == 0:
            dp[i][j] += dp[i][j-1] + l[i][j]
        elif j == 0:
            dp[i][j] += dp[i-1][j] + l[i][j]
        else:
            temp =  max(dp[i][j-1], dp[i-1][j])
            dp[i][j] += temp+l[i][j]

# print(*dp,sep = "\n")
# print(dp[n-1][n-1])
res = to_decimal(dp[n-1][n-1])
print(res)


