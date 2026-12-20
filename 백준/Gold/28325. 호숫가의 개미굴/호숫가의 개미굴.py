n = int(input())
lst = list(map(int, input().split()))
result = []
checks = [False] * n #개미의 여부
cnt = sum(lst)
for i in range(n):
    if lst[i] > 0:
        lst = lst[i:] + lst[:i]
        break 
#큰 방에 개미를 넣는 반복문
for i in range(n):
    if lst[i] != 0 : continue #
    bf = (i-1)%n
    if not checks[bf]:
        if i == n-1 and checks[0]: continue
        checks[i] = True
        cnt += 1

print(cnt)