n = int(input())

lst = list(map(int,input().split()))
stack = []
ans_lst = []


for i in range(n-1,-1,-1):
    num = lst[i]
    while stack and stack[-1] <= num:
        stack.pop()
    if stack:
        ans_lst.append(stack[-1])
    else:
        ans_lst.append(-1)
    stack.append(num)

ans_lst = ans_lst[::-1]
print(*ans_lst)