n = int(input())

l = list(map(int,input().split()))

l.sort()

ans = 0

for i in l:
    if i == l.count(i):
        ans = i
if ans == 0 and 0 in l:
    ans = -1
print(ans)