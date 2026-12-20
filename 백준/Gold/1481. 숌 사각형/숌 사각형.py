def base_set(n,d):
    for i in range(n - d + 1):
        for j in range(n):
            if j < n - d + 1:
                shom_square[i][j] = 0
            else:
                shom_square[i][j] = j - (n - d)
    for j in range(n - d + 1):
        for i in range(n):
            if i < n - d + 1:
                shom_square[i][j] = 0
            else:
                shom_square[i][j] = i - (n - d)


    for i in range(n):
        for j in range(n):
            if shom_square[i][j] == -1:
                continue
            check_row[i][shom_square[i][j]] = True
            check_column[j][shom_square[i][j]] = True



def back_tracking(r,c):
    global n,d
    if r == n-1 and c == n or d == 1:
        for i in range(n):
            print(*shom_square[i])
        exit()
    start = n-d+1
    if c == n:
        c = start
        r += 1
    for i in range(d):
        if check_row[r][i] == True or check_column[c][i] == True:
            continue
        check_row[r][i] = check_column[c][i] = True
        shom_square[r][c] = i
        back_tracking(r,c+1)
        check_row[r][i] = check_column[c][i] = False


n , d = map(int,input().split())



shom_square = [[-1]*n for i in range(n)]
check_row = [[False]*d for i in range(n)]
check_column = [[False]*d for i in range(n)]
base_set(n,d)
back_tracking(n-d+1,n-d+1)