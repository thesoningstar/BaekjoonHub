import sys
from functools import cmp_to_key

n = int(input())

time = []

def cmp_key(A,B):
    a,b = A[0],A[1]
    c,d = B[0],B[1]
    if a == 0:
        return 1
    elif c == 0:
        return -1
    elif b == 0 and d == 0:
        if a < b:
            return -1
        else:
            return 1
    if b*c < a *d:
        return -1
    else:
        return 1


for i in range(n):
    time.append(list(map(int,sys.stdin.readline().split())))

time = sorted(time,key=cmp_to_key(cmp_key))
# print(time)
t = 0

# print(time)
for i in time:
    t += t*i[0]
    t += i[1]
    t %= 40000
print(t)

