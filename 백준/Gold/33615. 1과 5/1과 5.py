t = int(input())

for _ in range(t):
    num = input()
    if "5" not in num:
        if len(num) == 3:
            print(0,3)
        elif len(num) % 2 == 1:
            print(1, 11)
        else:
            print(0, 11)
    elif "1" not in num:
        print(0, 5)
    else:
        total_num = 0
        for i in num:
            total_num += int(i)
        if total_num % 3 == 0:
            print(0,3)
        elif total_num % 3 == 2:
            f_idx = num.index("5")
            print(f_idx+1,3)
        else:
            f_idx = num.index("1")
            print(f_idx+1,3)