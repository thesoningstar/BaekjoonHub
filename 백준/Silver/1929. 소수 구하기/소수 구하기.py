def Eratosthenes_Prime():

    for i in range(2,1000004):
        temp = i
        if Check[i]:
            continue
        Prime_Num.append(i)
        while temp <=1000004:
            Check[temp] = True
            temp += i




Prime_Num = []
Check = [False]*1000005
Eratosthenes_Prime()
a,b = map(int,input().split())

for i in Prime_Num:
    if b < i:
        break
    if a <= i:
        print(i)
