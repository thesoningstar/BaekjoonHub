n = int(input())

dp = [True]*1005

dp[2] = False

for i in range(4,n+1):
    if not(dp[i-1] and dp[i-3]):
        dp[i] = True
    else:
        dp[i] = False

if dp[n]:
    print("SK")
else:
    print("CY")