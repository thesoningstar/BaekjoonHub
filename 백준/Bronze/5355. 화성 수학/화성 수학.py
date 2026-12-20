t = int(input())


for i in range(t):
    st = input().split()

    num = float(st[0])

    for i in st[1:]:
        if i == "@":
            num *= 3
        elif i == "%":
            num += 5
        elif i =="#":
            num -= 7
    print("%.2f"%num)