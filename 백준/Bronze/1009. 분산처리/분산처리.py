import sys
input = sys.stdin.readline

n = int(input())




for _ in range(n):
    a,b = map(int,input().split())
    l = []
    num = a
    for i in range(4):
        l.append(num%10)
        num *= a
    # print(l)
    k = b % 4
    k -= 1
    k %= 4
    if l[k] == 0:
        print(10)
    else:
        print(l[k])
