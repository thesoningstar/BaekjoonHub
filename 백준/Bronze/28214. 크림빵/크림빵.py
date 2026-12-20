n, k, p = map(int,input().split())

l = list(map(int,input().split()))

temp = []
cnt = 0
for i in range(n*k):
    temp.append(l[i])
    if len(temp) == k:
        if temp.count(0) < p:
            cnt += 1
        temp = []

print(cnt)