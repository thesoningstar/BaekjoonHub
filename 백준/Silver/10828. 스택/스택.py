#######오류 check sys.stdin.readline 은 개행문자까지 포함하여 입력됨 
####### 문자로 사용시에 따로 예외처리 필요 
import sys

n = int(sys.stdin.readline())

stack = []
for _ in range(n):
    t = sys.stdin.readline().rstrip()
    if t[1] == "u":
        t = t.split()
        stack.append(int(t[1]))
    else:
        if t == "top":
            if stack ==[]:
                print(-1)
            else:
                print(stack[-1])

        if t == "size":
            print(len(stack))
        if t == "pop":
            if stack == []:
                print(-1)
            else:
                print(stack[-1])
                stack.pop()
        if t == "empty":
            if stack == []:
                print(1)
            else:
                print(0)
