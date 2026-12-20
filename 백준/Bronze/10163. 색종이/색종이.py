board = []
for i in range(1002):
    board.append([0]*1002)

n = int(input())

for t in range(1,n+1):
    x,y,r,c = map(int,input().split())
    for i in range(x,x+r):
        for j in range(y,y+c):
            board[i][j] = t


for i in range(1,n+1):
    s = 0
    for j in board:
        s += j.count(i)
    print(s)
