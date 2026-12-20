MOD = 1000000007

dp = {}

dp[0] = 0
dp[1] = 1
dp[2] = 1

def fibonacci(n):
    if n not in dp:
        if n % 2 == 1:
            bf = fibonacci(n // 2)
            af = fibonacci(n // 2 + 1)
            dp[n] = (bf ** 2 + af ** 2) % MOD
        else:
            bf = fibonacci(n // 2)
            af = fibonacci(n // 2 - 1)
            dp[n] = (bf * (bf + 2 * af)) % MOD

    return dp[n]

N = int(input())

fibonacci(N)

print(dp[N])