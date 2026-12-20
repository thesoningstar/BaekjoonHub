n = int(input())

l = list(map(int,input().split()))

square_l = [l[i]*l[i] for i in range(n)]

squar_l_sum = sum(square_l)

l_sum = sum(l)

result = (l_sum**2 - squar_l_sum)//2

print(result % 1000000007)



