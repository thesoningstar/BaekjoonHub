import sys
input = sys.stdin.readline



n = int(input())

prefix = []

for i in range(n+1):
    temp = [0]*(n+1)
    prefix.append(temp)

for i in range(1,n+1):
    l = list(map(int,input().split()))

    for j in range(1,n+1):
        prefix[i][j] = prefix[i][j-1] + prefix[i-1][j] - prefix[i-1][j-1] + l[j-1]

max_profit = prefix[1][1]

for k in range(n):
    for i in range(1,n-k+1):
        for j in range(1,n-k+1):
            fit = prefix[i+k][j+k] - prefix[i-1][j+k] - prefix[i+k][j-1] + prefix[i-1][j-1]
            max_profit = max(max_profit,fit)
print(max_profit)