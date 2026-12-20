t = int(input())

MOD = 1000000007
dp = [0]*101011
dp_left = [0]*101011
dp_right = [0]*101011
leef = [0]*101011

dp[0] = 1
dp_left[0] = 1
dp_right[0] = 1
leef[0] = 1
dp[1] = 3
dp_left[1] = 2
dp_right[1] = 2
leef[1] = 2
for i in range(1,t+1):
    a,b = map(int,input().split())
    if i < 2: continue
    leef[i] = (leef[a] + leef[b])%MOD
    dp[i] = (dp[a] + dp[b] + dp_left[b]*leef[a] + dp_right[a]*leef[b]-1)%MOD
    dp_left[i] = (dp_left[a] + dp_left[b] + leef[b] - 1)%MOD
    dp_right[i] = (dp_right[a] + dp_right[b] + leef[a] - 1)%MOD

for i in range(1, t+1):
    print(dp[i])