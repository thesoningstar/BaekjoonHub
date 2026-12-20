
def recur(hp, point, index):
    global n
    if hp <= 0:
        return
    
    if index == n:
        ans_l.append(point)
        return

    recur(hp - hp_l[index], point + happy_l[index], index + 1)
    recur(hp, point, index + 1)


n = int(input())
hp_l = list(map(int,input().split()))
happy_l = list(map(int,input().split()))

ans_l = []

recur(100,0,0)

res = max(ans_l)

print(res)