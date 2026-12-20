a_ap, a_hp = map(int,input().split())
b_ap, b_hp = map(int,input().split())

while True:
    a_hp -= b_ap
    b_hp -= a_ap

    if a_hp <= 0 or b_hp <= 0:
        break

if a_hp <= 0 and b_hp <= 0:
    print("DRAW")
elif a_hp <= 0:
    print("PLAYER B")
else:
    print("PLAYER A")