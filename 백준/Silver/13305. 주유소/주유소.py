n = int(input())
d = list(map(int,input().split()))
w = list(map(int,input().split()))


point = w[0]
prefix = 0
total = 0
for i in range(1,n):
    total += point*d[i-1]
    if point > w[i]:
        point = w[i]


print(total)