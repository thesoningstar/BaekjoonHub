n, k = map(int, input().split())
lst = []

for i in range(n):
    gender, grade = map(int, input().split())
    lst.append([gender, grade])

cnt = 0
for i in range(1,7):
    man = 0
    woman = 0
    for j in range(n):
        if lst[j][1] == i:
            if lst[j][0] == 0:
                woman += 1
            else:
                man += 1

    if man % k == 0:
        cnt += man//k
    else:
        cnt += man//k + 1

    if woman % k == 0:
        cnt += woman//k
    else:
        cnt += woman//k + 1

print(cnt)
