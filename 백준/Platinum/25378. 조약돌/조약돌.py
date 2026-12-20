n = int(input())
l = list(map(int,input().split()))

dp = [0]*(n+1)

dp[0] = 1

for i in range(1,n):
    temp = l[i]
    for j in range(i-1,-1,-1):
        temp = l[j] - temp
        if temp == 0:
            dp[i] = min(dp[i-1] + 1, dp[j - 1] + i - j)
            break
        elif j == 0 or temp < 0:
            dp[i] = dp[i - 1] + 1
            break

res = dp[n-1]
print(res)
