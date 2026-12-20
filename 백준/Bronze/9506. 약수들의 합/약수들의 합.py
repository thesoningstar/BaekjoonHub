
while True:
    n = int(input())
    if n == -1:
        break
    comon_divisor = []
    for i in range(1,n):
        if n % i == 0:
            comon_divisor.append(i)

    if sum(comon_divisor) == n:
        print(n,end= " = ")
        print(" + ".join(map(str,comon_divisor)))
    else:
        print(n,end = " ")
        print("is NOT perfect.")
 
            
