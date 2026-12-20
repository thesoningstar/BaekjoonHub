n = int(input())

A = n // 300 
n %= 300 

B = n // 60
n %= 60 

C = n//10
n %= 10 

if n != 0:
    print(-1)
else:
    print(A,B,C)