a_card = list(map(int,input().split()))
b_card = list(map(int, input().split()))

a_score = 0
b_score = 0
last_win = -1

for i in range(10):
    a,b = a_card[i],b_card[i]
    if a > b :
        a_score += 3
        last_win = 1
    elif b > a:
        b_score += 3
        last_win = 2
    else:
        a_score += 1
        b_score += 1
print(a_score, b_score)
if a_score > b_score:
    print("A")
elif a_score < b_score:
    print("B")
else:
    if last_win == 1:
        print("A")
    elif last_win == 2:
        print("B")
    else:
        print("D")