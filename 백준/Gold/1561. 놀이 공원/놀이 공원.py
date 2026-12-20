import sys
input = sys.stdin.readline

#분에 탑승 하려면 ??
#해당 탑승 번호는 배수관계반드시....



n , m = map(int,input().split())
boarding_time = list(map(int,input().split()))

if n <= m :
    print(n)
high = 2000000000 * 10000 * 30

row = 1

while row<=high:
    mid = (high + row)//2
    total = m
    for i in boarding_time:
        total += mid//i
    if n <= total:
        time = mid
        high = mid-1
    else:
        row = mid+1

person = m
for i in boarding_time:
    person += (time-1)//i

for i in range(m):
    if time % boarding_time[i] == 0:
        person+=1
        if person == n:
            print(i+1)
            exit(0)



## 탑승 가능 시간에서?? 하나전 상황을 구하고
## 그 다음 시간에 나누어 떨어지는 사람??

