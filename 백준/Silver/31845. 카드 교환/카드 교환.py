n, m = map(int,input().split())
l = list(map(int,input().split()))


l.sort(reverse= True)
s = 0

while len(l) != 0 and m > 0:
    if l[0] > 0 :
        s += l.pop(0)
    if l:
        l.pop()
    m -= 1

print(s)