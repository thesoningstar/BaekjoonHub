l , p = map(int,input().split())

arr = list(map(int,input().split()))

check_p = l*p 

for i in range(len(arr)):
    print(arr[i] - check_p , end= " ")