n = int(input())
x_pos = list(map(int, input().split()))

lst = [0]*(x_pos[-1]+2)

for x in x_pos:
    lst[x] = 1

cnt = 0
cur = 0
while cur < x_pos[-1]:
    if lst[cur+2] == 0:
        cur += 2
    elif lst[cur+1] == 0:
        cur += 1
    else:
        print(-1)
        exit()
    cnt += 1
print(cnt)
