n = int(input())
l = [int(input()) for i in range(n)]

add_cnt = 0
stack = []
for i in range(n):
    if len(stack) == 0:
        stack.append(l[i])
    else:
        if stack[-1] > l[i]:
            stack.append(l[i])
        else:
            add_cnt += l[i] - stack[-1]
            while stack:
                if stack[-1] > l[i]:
                    break
                stack.pop()
            stack.append(l[i])
if len(stack) > 1:
    add_cnt +=  stack[0] - stack[-1]
print(add_cnt)
