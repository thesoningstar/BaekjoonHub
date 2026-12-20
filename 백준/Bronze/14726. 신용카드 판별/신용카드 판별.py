t = int(input())

for _ in range(t):
    lst = list(map(int,input()))

    for i in range(len(lst)-1,-1,-1):
        if i % 2 == 0:
            num = lst[i]*2
            if num >= 10:
                num = num//10 + num%10

            lst[i] = num

    check = sum(lst)
    if check % 10 == 0:
        print("T")
    else:
        print("F")