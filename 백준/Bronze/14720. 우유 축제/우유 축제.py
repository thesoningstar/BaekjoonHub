n = int(input())

l = list(map(int,input().split()))

state = 0
cnt = 0 
for i in l:
    if i == state:
        state += 1
        state%= 3
        cnt += 1

print(cnt)