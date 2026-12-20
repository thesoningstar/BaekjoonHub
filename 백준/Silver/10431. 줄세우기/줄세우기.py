def count_step(k):
    total_step = 0
    for i in range(1,20):
        for j in range(0,i):
            if k[i] < k[j]:
                total_step+=1
    return total_step

n = int(input())

l = [list(map(int,input().split())) for i in range(n)]

for i in range(n):
    cnt = count_step(l[i][1:])
    print(i+1 , cnt)