n = int(input())
l = []
for i in range(n):
    temp = list(input())
    l.append(temp)

gom_list = []
for i in range(n):
    for j in range(n):
        if l[i][j] == "G":
            gom_list.append([i,j])

row_list = []
col_list = []

for r,c in gom_list:
    row_list.append(r)
    col_list.append(c)

row_list.sort()
col_list.sort()

row_min = min(n-1-row_list[0], row_list[-1])
col_min = min(n-1-col_list[0], col_list[-1])

res = 0
if len(row_list) + len(col_list) == 2:
    pass
elif row_list[0] == row_list[-1]:
    res = col_min
elif col_list[0] == col_list[-1]:
    res = row_min
else:
    res = row_min + col_min
print(res)