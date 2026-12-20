from collections import deque
n,p,k = map(int, input().split())

lst = []
for i in range(n):
    t, a = map(int,input().split())
    lst.append([t,a])
lst.sort()
ques = []
for i in range(6):
    temp = deque()
    ques.append(temp)
for t,a in lst:
    ques[a].append(t)

total = 0
time = 0
k_ = k
while True:
    candidates= []
    for i in range(1,6):
        if ques[i]:
            candidates.append([ques[i][0],i])
    if not candidates:
        break
    candidates.sort()
    flag = False
    for t,idx in candidates:
        if time >= t and  k_ - idx >= 0:
            total += time - t
            k_ -= idx
            flag = True
            ques[idx].popleft()
            break
    if not flag:
        time += p
        k_ = k
print(total)
