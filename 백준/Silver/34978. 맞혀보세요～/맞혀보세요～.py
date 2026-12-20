n = int(input())

d = {}

for i in range(n):
    lst = input().split()
    a,b,c = lst[:1],lst[1:2],lst[2:]
    d[a[0]] = c

flag = False

txt = input()
for i in range(len(txt)-1):
    if txt[i] in d and txt[i+1] not in d[txt[i]]:
        flag = True

if flag:
    print("no")
else:
    print("yes")
