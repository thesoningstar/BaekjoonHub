n, m = map(int, input().split())
team_l = []
for i in range(n):
    temp = list(map(int,input().split()))
    team_l.append(temp)
cheak = team_l[0][:2]
team_l.sort(key = lambda x : -x[-1])
cnt = 0
k = 0
for i in range(m):
    x, y = map(int, input().split())
    flag = False
    if k == 1:
        k = 0
        continue
    for x1,y1,s,d in team_l:
        if (abs(x1 - x)**2 + abs(y1-y)**2)**0.5 <= s:
            if [x1,y1] == cheak:
                cnt += 1
            flag = True
            break
    if not flag:
        k = 1



print(cnt)
