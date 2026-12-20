

n = int(input())

b = list(map(int,input().split()))

stack = []
stack_idx = []

for i in range(n):
    while stack != []:
        if stack[-1] > b[i]:
            print(stack_idx[-1], end = " ")
            stack.append(b[i])
            stack_idx.append(i+1)
            break
        else:
            stack.pop()
            stack_idx.pop()
    if stack == []:
        print(0 , end  = " ")
        stack.append(b[i])
        stack_idx.append(i+1)