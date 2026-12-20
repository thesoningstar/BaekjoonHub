q = int(input())

for i in range(q):
    a,b = map(int, input().split())
    if b % a == 0 and b > a:
        print(1)
    else:
        print(0)