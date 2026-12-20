dp = [0]*302
dp[1] = 1

for i in range(2,302):
    dp[i] = dp[i-1] + i

t = int(input())

for _ in range(t):
    n = int(input())
    ans = 0
    for i in range(1,n+1):
        ans += i*dp[i+1]
    print(ans)