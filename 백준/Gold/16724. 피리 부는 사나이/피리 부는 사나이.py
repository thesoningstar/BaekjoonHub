

def DFS(y,x):
    global cycle



    if finishd[y][x]:
        cycle +=1
        return
    if discoverd[y][x]:
        return
    discoverd[y][x] = True
    temp = Keyboard[location[y][x]]
    
    t_y = y + temp[0]
    t_x = x + temp[1]

    
    finishd[y][x] = True
    DFS(t_y,t_x)
    finishd[y][x] = False

    

cycle = 0
    
Keyboard = {"D":[1,0],"U":[-1,0],"L":[0,-1],"R":[0,1]}


N , M = map(int,input().split())

location = []



for i in range(N):
    location.append(input())

discoverd = [[False]*(M+1) for i in range(N+1)]
finishd = [[False]*(M+1) for i in range(N+1)]


for i in range(N):
    for j in range(M):
        if discoverd[i][j] == False:
            DFS(i,j)
print(cycle)

