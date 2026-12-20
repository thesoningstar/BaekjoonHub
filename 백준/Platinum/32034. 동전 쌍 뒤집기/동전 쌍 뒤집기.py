t = int(input())

for _ in range(t):
    n = int(input())
    coin_lst = input()
    t_lst = []
    total = 0
    for i,state in enumerate(coin_lst):
        if state == "T":
            t_lst.append(i)
    stack = []
    for idx in t_lst:
        if not stack:
            stack.append(idx)
        else:
            if (idx - stack[-1] - 1) % 2 == 0:
    
                total += idx - stack[-1]
                stack.pop()
            else:
                stack.append(idx)
    
    if stack:
        print(-1)
    else:
        print(total)