n = int(input())

lst = list(map(int, input().split()))

flag= False
for i in range(n//2):
    if lst[:i+1] == lst[-i-1:]:
        flag = True
if flag:
    print("yes")
else:
    print("no")
