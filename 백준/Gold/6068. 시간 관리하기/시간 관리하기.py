n = int(input())

l = []

for i in range(n):
    t,s = map(int,input().split())
    l.append([t, s])

l.sort(key = lambda x : x[1])

work_time = 0
breaktime = []

for t, s in l:
    work_time += t
    breaktime.append(s - work_time)

res = min(breaktime)

if res < 0:
    print(-1)
else:
    print(res)

