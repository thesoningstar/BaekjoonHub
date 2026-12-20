import sys
input = sys.stdin.readline
n = int(input())
l = [list(map(int, input().split())) for i in range(n)]
dp = [0, 0, 0]

dp[0],dp[1],dp[2] = l[0][0],l[0][1],l[0][2]

for i in range(1, n):
    temp = [0,0,0]
    temp[0]= max(dp[0], dp[1]) + l[i][0]
    temp[1] = max([dp[0], dp[1], dp[2]]) + l[i][1]
    temp[2] = max(dp[1], dp[2]) + l[i][2]
    dp[0],dp[1],dp[2] = temp[0],temp[1],temp[2]

big = max([dp[0], dp[1], dp[2]])
dp[0],dp[1],dp[2] = l[0][0],l[0][1],l[0][2]
for i in range(1, n):
    temp = [0,0,0]
    temp[0] = min(dp[0], dp[1]) + l[i][0]
    temp[1] = min([dp[0], dp[1], dp[2]]) + l[i][1]
    temp[2] = min(dp[1], dp[2]) + l[i][2]
    dp[0], dp[1], dp[2] = temp[0],temp[1],temp[2]

small = min([dp[0], dp[1], dp[2]])

print(big, small)


