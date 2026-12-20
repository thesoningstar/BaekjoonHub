n = int(input())
l = list(map(int,input().split()))

increasing_dp = [0]*n
decreasing_dp = [0]*n
increasing_dp[0] = 1
decreasing_dp[0] = 1

for i in range(len(l)):
    temp = 1
    for j in range(i):
        if l[i] > l[j]:
            temp = max(temp,increasing_dp[j]+1)
    increasing_dp[i] = temp

for i in range(len(l)-1,-1,-1):
    temp = 1
    for j in range(len(l)-1,i,-1):
        if l[i] > l[j]:
            temp = max(temp,decreasing_dp[j]+1)
    decreasing_dp[i] = temp


result = 0
for i in range(n):
    temp = 0
    for j in range(i+1,n):
        if l[i] != l[j]:
            temp = max(temp, decreasing_dp[j])
    result = max(result,increasing_dp[i]+temp)


if len(set(l))==1:
    print(1)
else:
    print(result)