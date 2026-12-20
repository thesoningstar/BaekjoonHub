n = int(input())
win_point = [0]+list(map(int,input().split()))

m = int(input())
lose_point = [0]+list(map(int, input().split()))

k = int(input())


dp = [[0]*(1004)for i in range(1004)]
dp[1][0] = win_point[1]
dp[0][1] -= lose_point[1]

for i in range(0,n+1):
    for j in range(0,m+1):
        if i==0 and j == 0:
            continue
        elif i == 0:
            b = lose_point[j]
            if dp[i][j-1] % k != 0:
                b = min(dp[i][j-1] % k,b)
            dp[0][j] = dp[0][j-1] - b
        elif j == 0:
            dp[i][0] = dp[i-1][0] + win_point[i]
        else:
            b = lose_point[j]
            if dp[i][j-1] % k != 0 :
                b = min(dp[i][j-1] % k, b)
            temp_win = dp[i-1][j] + win_point[i]
            temp_lose = dp[i][j-1] - b
            dp[i][j] = max(temp_win,temp_lose)
res = dp[n][m]

# print(*dp,sep="\n")
print(res)

