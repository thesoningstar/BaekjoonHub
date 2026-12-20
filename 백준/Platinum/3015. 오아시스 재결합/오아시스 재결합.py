import sys
input = sys.stdin.readline

n = int(input())
l = [int(input()) for i in range(n)]
stack = []
#stack 크기 순으로 유지한다.
see_cnt = 0
for i in l:
    if not stack:
        stack.append([i,1])
    else:
        cnt = 0
        s_cnt = 1
        while stack:
            if stack[-1][0] <= i:
                if stack[-1][0] == i:
                    s_cnt += stack[-1][1]
                cnt += stack[-1][1]
                stack.pop()
            else:
                break
        if len(stack) != 0 : cnt += 1
        see_cnt += cnt
        stack.append([i,s_cnt])
        # print(stack)

print(see_cnt)




