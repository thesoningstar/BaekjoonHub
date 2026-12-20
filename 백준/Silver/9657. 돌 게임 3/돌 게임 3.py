MAX = 1001

n = int(input())
dp = [False] * MAX

#기저 사례
dp[1] = dp[3] = dp[4] = True

for i in range(5,n+1):
    if not(dp[i-1] and dp[i-3] and dp[i-4]):
        dp[i] = True
    else:
        pass
if dp[n]:
    print("SK")
else:
    print("CY")
