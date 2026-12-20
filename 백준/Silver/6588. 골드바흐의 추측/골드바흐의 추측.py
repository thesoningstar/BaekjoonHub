import sys
input = sys.stdin.readline

is_p = [True]*1000001
is_p[0] = is_p[1] = False
for i in range(2,100001):
    if is_p[i]:
        for j in range(i+i, 1000001,i):
            is_p[j] = False
p_lst = []
for i in range(1000001):
    if is_p[i]: p_lst.append(i)

while True :
    n = int(input())
    if n == 0 : break

    for i  in p_lst:
        a = i
        b = n - i
        if is_p[b]:
            print(f"{n} = {a} + {b}")
            break