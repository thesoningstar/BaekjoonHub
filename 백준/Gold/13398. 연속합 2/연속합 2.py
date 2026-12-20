n = int(input())
l = [0]+list(map(int,input().split()))

dp = [-1000]*(n+1)
dp2 = [-1000]*(n+1)

for i in range(1,n+1):
    dp[i] = max(dp[i-1]+l[i], l[i])
    dp2[i] = max(dp2[i-1]+l[i], dp[i-1] )

result = max(max(dp),max(dp2))

print(result)