

n = int(input())

sangkun_card = []

sangkun_card = list(map(int, input().split()))

hashing = {}
for i in sangkun_card:
    if  i in hashing:
        hashing[i] += 1
    else:
        hashing[i] =1

m = int(input())

my_card = []
my_card = list(map(int,input().split()))
for i in my_card:
    if i not in hashing:
        print(0,end = " ")
    else:
        print(hashing[i],end=" ")