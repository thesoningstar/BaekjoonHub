n, m, k = map(int,input().split())


l = []

for i in range(n):
    t = list(input())
    t.sort()
    l.append(t)
l.sort()
l_t = []

for i in range(k):
    for k in l[i]:
        l_t.append(k)

l_t.sort()

new_t = "".join(l_t)

print(new_t)