lst = list(range(21))

for _ in range(10):
    a,b = map(int,input().split())
    length = (b-a+1)//2
    for i in range(length):
        lst[a+i],lst[b-i] = lst[b-i],lst[a+i]
print(*lst[1:])