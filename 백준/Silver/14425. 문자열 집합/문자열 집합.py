n, m = map(int, input().split())

d = {}

for i in range(n):
    t = input()
    d[t] = True
cnt = 0
for i in range(m):
    t = input()
    if t in d:
        cnt += 1
print(cnt)