n = int(input())

cnt = 0
for i in range(1,n+1):
    temp = str(i)
    k = 0
    for j in temp:
        k += int(j)
    if i % k == 0:
        cnt +=1

print(cnt)