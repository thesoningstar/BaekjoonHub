n = int(input())

lst = input()

flag = False
for i in range(n*2-1):
    if lst[i] == lst[i+1]:
        flag = True
        break
if flag:
    print("No")
else:
    print("Yes")