def is_goal(row, n):
    if lst[row][0] != "X" and lst[row][0] != "L":
        return False
    for c in range(1, n-1):
        if lst[row][c] == "I":
            continue
        elif lst[0][c] == lst[1][c] == "L":
            row = 0 if row == 1 else 1
        else:
            return False

    if row == 0 and lst[0][n-1] == "L":
        return True
    elif row == 1:
        return True

n = int(input())
lst = []

row1 = list(input())
row2 = list(input())

lst.append(row1)
lst.append(row2)

res1 = is_goal(0,n)
res2 = is_goal(1,n)

if res1 or res2:
    print("YES")
else:
    print("NO")
