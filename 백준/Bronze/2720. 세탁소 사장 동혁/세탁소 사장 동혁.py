t = int(input())

for _ in range(t):
    cnts = [0]*4
    coins = [25,10,5,1]
    money = int(input())
    for i in range(4):
        cnts[i] = money//coins[i]
        money %= coins[i]
    print(*cnts)
