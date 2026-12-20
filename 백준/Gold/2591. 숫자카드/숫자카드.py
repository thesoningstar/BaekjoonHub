n = list(input())

l = []

temp = ""
for i in n:
    if i == "0":
        l[-1] = l[-1]+i
    else:
        l.append(i)

l = [0]+ list(map(int,l))

dp = [0]*(len(l))


dp[0] = 1
dp[1] = 1
for i in range(2,len(l)):
    if l[i] > 9:
        dp[i] = dp[i-1]
    elif l[i-1] > 4:
        dp[i] = dp[i-1]
    elif l[i-1] * 10 + l[i] > 34:
        dp[i] = dp[i-1]
    else:
        dp[i] = dp[i-1] + dp[i-2]

# print(dp)
print(dp[len(l)-1])