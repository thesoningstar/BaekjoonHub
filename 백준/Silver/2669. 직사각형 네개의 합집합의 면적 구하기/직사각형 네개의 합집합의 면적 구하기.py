rec = []

for i in range(4):
    rec.append(list(map(int,input().split())))

board = []
for i in range(120):
    board.append([0]*120)
cnt = 0
for i in rec:
    for j in range(i[0],i[2]):
        for k in range(i[1],i[3]):
            if board[j][k] == 0:
                cnt +=1
            board[j][k] = 1
print(cnt)
