def divide_conquer(r,c,size):
    check = lst[r][c]
    flag = False
    if size == 1:
        return str(check)
    for i in range(r,r+size):
        for j in range(c,c+size):
            if check!= lst[i][j]:
                flag = True
    if not flag:
        return str(check)
    res = "("
    res += divide_conquer(r,c,size//2)
    res += divide_conquer(r, c+ size//2, size//2 )
    res += divide_conquer(r+size//2,c,size//2)
    res += divide_conquer(r+size//2, c+size//2, size//2)

    res += ")"

    return res

n = int(input())

lst = [list(map(int, input())) for i in range(n)]


res = divide_conquer(0,0,n)
print(res)
