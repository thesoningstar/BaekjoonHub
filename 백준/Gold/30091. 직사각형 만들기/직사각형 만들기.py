n = int(input())
lst = list(map(int, input().split()))
d = {}
l_d = {}

for i in lst:
    if i not in l_d:
        l_d[i] = 1
    else:
        l_d[i] += 1

lst = list(l_d.keys()) #키들로 변경

for i in range(len(lst)):
    a = lst[i]
    cnt = l_d[a] // 2
    d[a+a] = a*a*cnt

for i in range(len(lst)-1):
    for j in range(i+1, len(lst)):
        a, b = lst[i], lst[j]
        cnt = min(l_d[a], l_d[b])
        if a+b not in d:
            d[a+b] = a*b*cnt
        else:
            d[a+b] += a*b*cnt

res = max(d.values())
print(res)