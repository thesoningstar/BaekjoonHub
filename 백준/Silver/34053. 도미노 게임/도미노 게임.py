n,m = map(int,input().split())


lst = []
for i in range(n):
    temp = list(map(int,input().split()))
    for n in temp:
        lst.append(n)

total = sum(lst)
small = min(lst)

total -= small

print(total)
    