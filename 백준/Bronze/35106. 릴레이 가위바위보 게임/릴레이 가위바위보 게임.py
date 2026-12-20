n = int(input())

lst = list(map(int, input().split()))

cnt_l = [0]*3

for i in lst:
    cnt_l[i-1]+=1

r1 = cnt_l.index(n+1)+1
r2= cnt_l.index(n-1)+1

print(r2)
print(r1)
