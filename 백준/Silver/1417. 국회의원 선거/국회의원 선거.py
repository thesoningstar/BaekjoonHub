n = int(input())
p = []
cnt = 0
for _ in range(n):
    a = int(input())
    p.append(a)
while 100:
    if p[0] == max(p) and p.count(p[0]) == 1:
        print(cnt)
        break
    k = p[1:].index(max(p)) + 1
    p[k] -= 1
    p[0] += 1
    cnt += 1