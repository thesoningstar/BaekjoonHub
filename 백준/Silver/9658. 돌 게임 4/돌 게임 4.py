

n = int(input())

dp = [False]*1010

dp[1] = False
dp[2] = True
dp[3] = False
dp[4] = True
for i in range(5,1010):
    dp[i] = not(dp[i-1]and dp[i-3] and dp[i-4])

if dp[n]:
    print("SK")
else:
    print("CY")