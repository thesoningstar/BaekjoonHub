n = int(input())

l = []
for i in range(n):
    temp = list(map(int, input().split()))
    l.append(temp)

ans_cnt = -1
ans_day = [0,0]

for i in range(0, 4):
    for j in range(i+1, 5):
        cnt = 0
        for k in range(n):
            if l[k][i] == 1 and l[k][j] == 1:
                cnt += 1
        if cnt > ans_cnt:
            ans_cnt = cnt
            ans_day = [i, j]

print(ans_cnt)
state = [0,0,0,0,0]
state[ans_day[0]] = 1
state[ans_day[1]] = 1

print(*state)