n = int(input())

lst = list(map(int, input().split()))

stack = lst[::-1]
wait_stack = []

res = True
idx = 1
while stack or wait_stack:
    if stack and stack[-1] == idx:
        stack.pop()
        idx += 1
    elif wait_stack and wait_stack[-1] == idx:
        wait_stack.pop()
        idx += 1
    else:
        if not stack:
            res= False
            break
        else:
            num = stack.pop()
            wait_stack.append(num)

# print(wait_stack)

if stack == wait_stack == []:
    print("Nice")
else:
    print("Sad")


