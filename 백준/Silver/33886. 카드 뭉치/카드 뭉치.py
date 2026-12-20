n = int(input())

lst = [0] + list(map(int,input().split()))

dp = [0]*(3005)

dp[1] = 1
#누군가에 포함이 안된다면 제일 큰 값
for i in range(2,n+1):
    dp[i] = dp[i-1] + 1
    for j in range(1,i):
        if lst[j] > i-j:
            dp[i] = min(dp[i],dp[j-1]+1)

print(dp[n])