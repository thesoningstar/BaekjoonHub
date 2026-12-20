n = int(input())
l = list(map(int,input().split()))

# 가장 작은 값이 붙어 있는가?
a,b = 0,0
a = min(l)
a_idx = l.index(a)
t = l[:]
t.remove(a)
b = min(t)

for i in range(n):
    idx = (a_idx + i + 2) % n
    if idx == a_idx:
        continue
    if l[idx] == b:
        b_idx = idx
        break

for i in range(n-4):
    if a > b:
        a -= 1
    else:
        b -= 1

if n>3:
    a -= 2
    b -= 2
    if abs(a_idx - b_idx) == 1:
        if a < b:
            a+=1
        else:
            b+=1
elif n == 3 :
    a -= 1
    b -= 1


print(max(a,b))