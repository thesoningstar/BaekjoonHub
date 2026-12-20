import sys
input = sys.stdin.readline


t = int(input())

for _ in range(t):
    n  = int(input())
    l = []
    cnt = 1

    for i in range(n):
        l.append(list(map(int,input().split())))
    l.sort()
    small = l[0][1]
    for i in range(1,n):
        if small > l[i][1]:
            cnt+=1
            small = l[i][1]
    print(cnt)
