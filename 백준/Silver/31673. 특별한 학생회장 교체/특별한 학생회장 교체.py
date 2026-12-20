n, m = map(int,input().split())

v = list(map(int,input().split()))
v.sort(reverse=True)
total = sum(v)

cnt = 0
idx = 0
for i in range(n):
    cnt += v[i]
    if cnt >= (total+1)//2:
        idx = i
        break
result = m//(idx+1+1)
print(result)
