n = int(input())
l = [int(input()) for i in range(n)]
if n ==1:
    print(l[0])
    exit()
dp = [0]*(n+1)
dp[1],dp[2] = l[0],l[0]+l[1]

for i in range(3,n+1):
    dp[i] = max(dp[i-2],l[i-1-1]+dp[i-3])+l[i-1]
    dp[i] = max(dp[i],dp[i-1])

print(max(dp))



