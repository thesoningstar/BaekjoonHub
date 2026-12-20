import sys
input = sys.stdin.readline
q = int(input())

stack = []
cmd_stack = []
for _ in range(q):
    cmd = list(map(int,input().split()))
    if len(cmd) == 1:
        n = cmd[0]
        if n == 4:
            print(len(stack))
        elif n == 5:
            if stack:
                print(stack[-1])
            else:
                print(-1)
        elif n == 2:
            bf = stack.pop()
            cmd_stack.append([2, bf])
    else:
        n, data = cmd
        if n == 1:
            stack.append(data)
            cmd_stack.append([1, data])
        elif n == 3:
            for i in range(data):
                state, data = cmd_stack.pop()
                if state == 1:
                    stack.pop()
                elif state == 2:
                    stack.append(data)
