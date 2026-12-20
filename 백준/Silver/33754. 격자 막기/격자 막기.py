
n = int(input())
lst = []

for i in range(2):
    temp = list(map(int, input().split()))
    lst.append(temp)

flag = False
for c in range(n-1):
    if lst[0][c] == 0 and lst[1][c] == 0:
        flag = True
    elif lst[0][c] == 0 and lst[1][c+1] == 0:
        flag = True
    elif lst[1][c] == 0 and lst[0][c+1] == 0:
        flag = True

if flag:
    print(0)
else:
    if 0 in lst[0] or 0 in lst[1]:
        print(1)
    else:
        print(2)