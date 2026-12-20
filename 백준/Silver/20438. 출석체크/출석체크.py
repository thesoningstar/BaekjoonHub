import sys
input = sys.stdin.readline

n, k, q, m = map(int,input().split())

sleep_stu = list(map(int,input().split()))
check_stu = list(map(int,input().split()))
### 각 구간의 prefix를 구합

attendencd_check = [0]*(n+4)

for i in check_stu:
    if i in sleep_stu:
        continue
    for j in range(i,n+4,i):
        if j in sleep_stu:
            continue
        attendencd_check[j] = 1

prefix_sum = []

t = 0

for i in range(n+4):
    t += attendencd_check[i]
    prefix_sum.append(t)

for _ in range(m):
    a , b = map(int,input().split())
    total_stu = b-a+1
    total_stu -= prefix_sum[b] - prefix_sum[a-1]
    result = total_stu
    print(result)





