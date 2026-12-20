r,c = map(int, input().split())

lst = []
for i in range(r):
    temp = list(input())
    lst.append(temp)

ans_l = [["."]*c for i in range(r)]
drc = [(1,0),(-1,0),(0,1),(0,-1)]

for i in range(r):
    for j in range(c):
        if lst[i][j] == "X":
            cnt = 0
            for dr,dc in drc:
                tr,tc = i+dr, j+dc
                if tr<0 or tr>r-1 or tc<0 or tc>c-1:
                    cnt += 1
                elif lst[tr][tc] == ".":
                    cnt += 1
            if cnt <= 2:
                ans_l[i][j] = "X"
r_l = []
c_l = []
for i in range(r):
    for j in range(c):
        if ans_l[i][j] == "X":
            r_l.append(i)
            c_l.append(j)
for i in range(min(r_l), max(r_l)+1):
    for j in range(min(c_l), max(c_l)+1):
        print(ans_l[i][j],end = "")
    print()
