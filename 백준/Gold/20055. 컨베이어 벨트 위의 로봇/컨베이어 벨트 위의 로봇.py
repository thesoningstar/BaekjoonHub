from collections import deque

n, k = map(int,input().split())
l = list(map(int,input().split()))
robot_state = []
for i in l:
    temp = [i,False]
    robot_state.append(temp)

que = deque(robot_state)
cnt = 0
while True:
    cnt += 1
    temp = que.pop()
    que.appendleft(temp)

    if que[n-1][1] == True:
        que[n-1][1] = False

    for i in range(n-1,-1,-1):
        if que[i][1] == True and que[i+1][1] == False:
            if que[i+1][0] > 0 :
                que[i][1] = False
                que[i+1][1] = True
                que[i+1][0] -= 1

    if que[n-1][1] == True:
        que[n-1][1] = False

    if que[0][1] == False and que[0][0] > 0:
        que[0][1] = True
        que[0][0] -= 1
    c = 0
    for i in que:
        if i[0] == 0:
            c += 1
    if c >= k:
        break

print(cnt)