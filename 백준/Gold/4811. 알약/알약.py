def sol(n):
    dp = [[0]*31 for i in range(31)]
    #wcnt,hcnt
    dp[1][0] = 1
    dp[1][1] = 1
    for w in range(2,n+1):
        for h in range(w+1):
            if w == h:
                dp[w][h] = dp[w][h-1]
            else:
                dp[w][h] = dp[w-1][h] + dp[w][h-1]
    result = dp[n][n]
    print(result)


while True:
    n = int(input())
    if n == 0 : break
    sol(n)