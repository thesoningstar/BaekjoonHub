import sys
input = sys.stdin.readline

n, q = map(int, input().split())

l = list(map(int,input().split()))
l.sort()
prefix = [0]
for i in l:
    t = prefix[-1] + i
    prefix.append(t)

for i in range(q):
    left, right = map(int,input().split())
    res = prefix[right] - prefix[left-1]
    print(res)