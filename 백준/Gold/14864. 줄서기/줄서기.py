n, m = map(int,input().split())

card_l = list(range(n+1))


for i in range(m):
    x,y = map(int,input().split())
    card_l[x] += 1
    card_l[y] -= 1
card_check = card_l[:]
#리스트 복사
card_check.sort()
flag = False
for i in range(n+1):
    if i != card_check[i]:
        flag = True

if flag :
    print(-1)
else:
    for i in range(1,n+1):
        print(card_l[i],end = " ")
