
day = int(input())

l = list(map(int,input().split()))

cnt = 0

for i in l:
    if i% 10 == day%10:
        cnt+=1
print(cnt)