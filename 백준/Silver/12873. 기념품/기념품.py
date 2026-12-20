from collections import deque


n = int(input())

que = deque()

for i in range(1,n+1):
    que.append(i)


cnt = 0
#5개의 5번째 - > 맨뒤
#%0이라면 맨
kill_list = []
while len(que) != 0:
    cnt +=1
    mod_cnt = cnt**3 % len(que)
    if mod_cnt  == 0:
        kill_list.append(que[-1])
        que.pop()
    else:
        for i in range(mod_cnt-1):
            que.append(que[0])
            que.popleft()
        kill_list.append(que[0])
        que.popleft()

print(kill_list[-1])