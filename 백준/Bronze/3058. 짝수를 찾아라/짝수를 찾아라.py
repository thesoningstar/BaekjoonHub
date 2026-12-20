
t = int(input())

for _ in range(t):
    lst = input().split()
    lst = list(map(int, lst))
    even_lst = []

    for i in range(len(lst)):
        if lst[i] % 2 == 0:
            even_lst.append(lst[i])

    total = sum(even_lst)
    small = min(even_lst)
    print(total, small)