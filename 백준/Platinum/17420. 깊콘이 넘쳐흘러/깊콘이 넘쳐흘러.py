n = int(input())
a = list(map(int,input().split()))
b = list(map(int,input().split()))
l = []
for i in range(n):
    l.append([a[i],b[i]])

# print(l)
l.sort(key = lambda x : (x[1],-x[0]))

# print(l)
cnt = 0
min_time = 0
big = 0
for i in range(n):
    a, b = l[i]
    if min_time > a:
        ex = (min_time - a - 1)//30 + 1
        a += 30*ex
        cnt += ex
    if b > a:
        ex = (b - a - 1)//30 + 1
        a += 30*ex
        cnt += ex
    if i != n-1:
        if b == l[i+1][1]:
            # print(l[i], a)
            big = max(big,a)
            continue
    # print(l[i],a)
    min_time = max(a,big)



print(cnt)