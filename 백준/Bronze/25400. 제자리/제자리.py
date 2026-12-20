n = int(input())

list  = list(map(int,input().split()))

cnt = 1
for i in list:
    if cnt == i:
        cnt+=1

print((len(list)-(cnt-1)))