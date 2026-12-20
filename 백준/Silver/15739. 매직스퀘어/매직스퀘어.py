
def sol(k,n):

    for i in range(n):
        r = 0
        c = 0
        for j in range(n):
            c += l[i][j]
            r += l[j][i]
        if r != k or c != k:
            return False

    r = 0
    c = 0
    for i in range(n):
        r += l[i][i]
        c += l[i][n-1-i]
    if r != k or c !=k :
        return False

    return True

n = int(input())

l = [list(map(int,input().split())) for i in range(n)]

check = []
f = False
for i in l:
    for j in i:
        check.append(j)

check_num = n*(n**2+1) //2
check = set(check)

if len(check) != n*n:
    print("FALSE")
else:
    if sol(check_num,n):
        print("TRUE")
    else:
        print("FALSE")
