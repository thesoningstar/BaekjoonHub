n = int(input())
lst = list(map(int, input().split()))
lst2 = []
for i in lst:
    lst2.append(i)
d = {}
v = 0
lst2.sort() #오름차순 !!
for i in lst2:
    if i not in d:
        d[i] = v
        v += 1
for i in lst:
    print(d[i],end = " ")


