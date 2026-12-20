n = int(input())
l = list(map(int,input().split()))

dp = [[0]*(21) for i in range(n-1)]

dp[0][l[0]] = 1

for i in range(1,n-1):
    for num in range(21):
        temp = num + l[i]
        if temp < 21:
            dp[i][temp] += dp[i-1][num]
        temp = num - l[i]
        if temp >= 0:
            dp[i][temp] += dp[i-1][num]

res = dp[n-2][l[-1]]
print(res)

