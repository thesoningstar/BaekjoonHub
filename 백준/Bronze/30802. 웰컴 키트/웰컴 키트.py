n = int(input())

tee = list(map(int,input().split()))
t, p = map(int,input().split())


tee_cnt = 0
for i in range(6):
    tee_cnt += (tee[i]-1)//t + 1

a,b = n//p , n%p

print(tee_cnt)
print(a,b)