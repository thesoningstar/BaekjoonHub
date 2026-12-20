k = int(input())

for t in range(k):
    n , m = map(int,input().split())
    cnt = 0
    for i in range(1,n-1):
        for j in range(i+1,n):
            if (i*i + j*j + m) % (i*j) == 0:
                cnt+=1

    print(cnt)