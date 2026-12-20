n,m = map(int,input().split())

work_schedule = [input() for i in range(n)]
res = "ESCAPE FAILED"
for i in range(m):
    flag = False
    for j in range(n):
        if work_schedule[j][i] == "O":
            flag = True
    if not flag:
        res = i+1
        break

print(res)
