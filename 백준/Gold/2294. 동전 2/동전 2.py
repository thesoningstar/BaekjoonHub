n , k = map(int,input().split())

money = []
dp= [0]*(k+1)

for i in range(n):
    money.append(int(input()))

money.sort()

for i in range(1,k+1):
    temp = 987654321
    for j in money:
        if i - j >=0:
            temp = min(temp,dp[i-j]+1)
    dp[i] = temp

if dp[k] == 0 or dp[k]== 987654321 :
    print(-1)
else:
    print(dp[k])

