n = int(input())

for _ in range(n):
    lst = input().split(" ")
    lst = list(map(int, lst))
    lst = sorted(lst)

    total = sum(lst) - lst[0] - lst[-1]
    check = lst[-2] - lst[1]
    
    if check >= 4:
        print("KIN")
    else:
        print(total)



