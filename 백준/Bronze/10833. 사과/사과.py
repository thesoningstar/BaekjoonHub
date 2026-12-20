n = int(input())

cnt = 0
for i in range(n):
    p,apple = map(int,input().split())

    t = apple%p
    cnt+=t

print(cnt)