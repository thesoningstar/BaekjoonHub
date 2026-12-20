import sys
input = sys.stdin.readline
n = int(input())

l = []

for i in range(n):
    temp = list(map(int,input().split()))
    l.append(temp)

l.sort()
ans = []
total = 0
end_line = -1000000001
start_line = -1000000001
for s,e in l:
    if end_line < s:
        total = end_line - start_line
        ans.append(total)
        start_line = s
        end_line = e
    else:
        end_line = max(end_line,e)


ans.append(end_line- start_line)
result = sum(ans)
print(result)