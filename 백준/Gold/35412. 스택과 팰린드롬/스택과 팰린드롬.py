n = int(input())
s = list(input())


stack = []

for i in s:
    if stack and stack[-1] == i:
        stack.pop()
    elif len(stack)>1 and stack[-2] == i:
        stack.pop()
        stack.pop()
    else:
        stack.append(i)
if stack:
    print("".join(stack))
else:
    print(-1)