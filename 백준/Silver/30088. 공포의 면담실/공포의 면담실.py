n = int(input())

lst = []

for i in range(n):
    l = list(map(int,input().split()))
    time = sum(l[1:])
    lst.append(time)

lst.sort()

prefix_l = []
prefix = 0
for time in lst:
    prefix += time
    prefix_l.append(prefix)

print(sum(prefix_l))