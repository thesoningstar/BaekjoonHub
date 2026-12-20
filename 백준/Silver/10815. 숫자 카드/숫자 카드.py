n = int(input())
card1 = list(map(int,input().split()))

m = int(input())
card2 = list(map(int,input().split()))

d = {}
for i in card1:
    d[i] = True

for i in card2:
    if i in d.keys():
        print(1,end = " ")
    else:
        print(0,end = " ")
