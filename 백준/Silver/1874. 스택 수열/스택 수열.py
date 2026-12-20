n = int(input())
lst = [int(input()) for _ in range(n)]
idx = 0
stack = []
ans = []
for i in range(1,n+1):
    stack.append(i)
    ans.append("+")
    while stack and idx!=n and stack[-1] == lst[idx]:
        stack.pop()
        ans.append("-")
        idx+=1

if stack:
    print("NO")
else:
    for s in ans:
        print(s)