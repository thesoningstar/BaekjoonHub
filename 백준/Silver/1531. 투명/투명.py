def mosaic(x1,y1,x2,y2):
    for i in range(x1, x2+1):
        for j in range(y1,y2+1):
            l[i][j]+=1



n,m = map(int,input().split())

l = [[0] * 105 for i in range(105)]


for i in range(n):
    a,b,c,d = map(int,input().split())
    mosaic(a,b,c,d)
cnt = 0
for i in range(101):
    for j in range(101):
        if l[i][j] > m:
            cnt+=1

print(cnt)