def is_winner(r, c):
    for k in range(4):
        cnt = 0#구사과의 돌의 개수
        flag = False#빈칸의 여부
        for i in range(5):
            dr, dc = drc[k]
            #범위에 대한 예외처리
            if r+dr*i < 0 or r+dr*i > 9 or c+dc*i<0 or c+dc*i >9:
                continue
            if board[r+dr*i][c+dc*i] == "X":
                cnt += 1
            elif board[r+dr*i][c+dc*i] == ".":
                flag = True
        if cnt == 4 and flag:
            return True
    return False


board = []

for i in range(10):
    row = list(input())
    board.append(row)

drc = [(0,1),(1,0),(1,1),(1,-1)]#rc의 변화량

result = 0
for i in range(10):
    for j in range(10):
        if is_winner(i,j):
            result = 1
print(result)
