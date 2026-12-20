def toggle_board(a, b):
    for i in range(a+1):
        for j in range(b+1):
            board[i][j] = not(board[i][j])
            
        
n, m = map(int,input().split())

board = [list(map(lambda x : x == "1",input())) for i in range(n)]
#앞면 : False
#뒷면 : True


total = 0
for i in range(n-1,-1,-1):
    for j in range(m-1,-1,-1):
        if board[i][j]:
            toggle_board(i,j)
            total += 1
print(total)