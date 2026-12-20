a, k = map(int, input().split())
l = list(map(int, input().split()))
cnt = 0
result = []
for i in range(a):
    max_idx = 0
    for j in range(a-i):
        if l[max_idx] < l[j]:
            max_idx = j
    if max_idx != a-1-i:
        cnt+=1
        if k == cnt:
            result = [l[a-1-i], l[max_idx]]

    l[max_idx], l[a-1-i] = l[a-1-i], l[max_idx]

if cnt < k:
    print(-1)
else:
    print(result[0],result[1])