n = int(input())

money = 1000
money -= n

l = [500,100,50,10,5,1]
cnt = 0

for i in range(len(l)):
    cnt += money // l[i]
    money %= l[i]

print(cnt)