from collections import deque
def except_check(temp,cnt):
    if temp>500000 or temp < 0:
        return False
    elif check[temp][cnt%2] != -1:
        return False
    else:
        return True

def bfs():
    global n
    que = deque()
    que.append([n,0])
    check[n][0] = 0
    while que:
        q = que.popleft()
        cur_p,cnt = q[0],q[1]
        temp = [cur_p-1,cur_p+1,cur_p*2]
        for i in temp:
            if not except_check(i,cnt+1):
                continue
            que.append([i,cnt+1])
            check[i][(cnt+1)%2] = cnt+1

#최초로 짝수인지 홀수인지도 중요 두가지 정보를 모두 확인

n,m = map(int,input().split())
check = [[-1,-1] for i in range(500001)]
bfs()
time = 0

while m<=500000:
    if check[m][time%2] <= time :
        print(time)
        exit()
    time+=1
    m+=time
print(-1)