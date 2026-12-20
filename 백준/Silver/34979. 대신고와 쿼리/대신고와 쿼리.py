

n, q = map(int,input().split())
school = [[0]*n for i in range(n)]

drc = [(1,0),(-1,0),(0,1),(0,-1)]

for _ in range(q):
    lst = list(map(int,input().split()))
    if lst[0] == 1:
        r,c = lst[1]-1,lst[2]-1
        school[r][c] -= 1
        for dr,dc in drc:
            tr,tc = r+dr, c+dc
            if tr < 0 or tc < 0 or tr > n-1 or tc > n-1:
                continue
            school[tr][tc] -= 1
    else:
        floor = lst[1]-1
        small = min(school[floor])
        ans = school[floor].index(small)
        print(ans+1)

small = school[0][0]
for i in range(n):
    small = min(small,min(school[i]))
r,c = 0,0
f = False
for i in range(n):
    for j in range(n):
        if small == school[i][j]:
            r, c = i,j
            f = True
            break
    if f:
        break

print(r+1,c+1)


