n = int(input())
st = input()

cnt = 0
f = 0
a = ord(st[0])
for i in st[1:]:
    b = ord(i)
    if abs(a-b) == 1:
        cnt+=1
    else:
        cnt=0
    if cnt >= 4:
        f = 1
    a = b


if f == 1:
    print("YES")
else:
    print("NO")
