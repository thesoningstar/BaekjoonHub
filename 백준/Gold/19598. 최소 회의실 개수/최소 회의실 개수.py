import sys

input = sys.stdin.readline

l = []

n = int(input())

for i in range(n):
    s,e = map(int,input().split())

    l.append([s, 1])
    l.append([e,-1])

l.sort()

cnt = 0
big = 0
for x,state in l:
    cnt += state
    big = max(big,cnt)
print(big)
