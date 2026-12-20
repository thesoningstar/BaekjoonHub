dp = [[0]*10 for i in range(1001)]

n = int(input())

for i in range(10):
    dp[1][i] = 1

for m in range(2,n+1):
    for k in range(10):
        temp = 0
        for i in range(0,k+1):
            temp += dp[m-1][i]
        temp %= 10007

        dp[m][k] = temp

result = 0

for i in range(10):
    result += dp[n][i]
    result %= 10007

print(result)
