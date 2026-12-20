drc = [(1,0),(-1,0),(0,1),(0,-1)]

r,c = map(int,input().split())

l = [list(input()) for i in range(r)]

flag = False

for i in range(r):
    for j in range(c):
        if l[i][j] == "W":
            for dr,dc in drc:
                temp_r = i + dr
                temp_c = j + dc
                if temp_c < 0 or temp_r < 0 or temp_c > c-1 or temp_r > r-1:
                    continue
                if l[temp_r][temp_c] == "S":
                    flag = True
        if l[i][j] == ".":
            l[i][j] = "D"
if flag:
    print(0)
else:
    print(1)
    for row in l:
        print(*row, sep = "")