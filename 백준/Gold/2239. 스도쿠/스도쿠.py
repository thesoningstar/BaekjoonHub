def ex1(r,c):
    return (r//3)*3 + c//3

def dfs(n):
    if n == 81:
        for row in sudoku:
            print(*row,sep="")
        exit()
    r, c = n//9, n%9

    if sudoku[r][c] != 0:
        dfs(n+1)
    else:
        for i in range(1, 10):
            if row_check[r][i] or col_check[c][i] or square_check[ex1(r,c)][i]:
                continue
            row_check[r][i] = True
            col_check[c][i] = True
            square_check[ex1(r,c)][i] = True
            sudoku[r][c] = i
            dfs(n+1)
            row_check[r][i] = False
            col_check[c][i] = False
            square_check[ex1(r,c)][i] = False
            sudoku[r][c] = 0



sudoku = [list(map(int,input())) for i in range(9)]

row_check = [[False]*10 for i in range(10)]
col_check = [[False]*10 for i in range(10)]
square_check = [[False]*10 for i in range(10)]
#초기 세팅
for r in range(9):
    for c in range(9):
        if sudoku[r][c] != 0:
            num = sudoku[r][c]
            row_check[r][num] = True
            col_check[c][num] = True
            square_check[(r//3)*3 + c//3][num] = True

dfs(0)
