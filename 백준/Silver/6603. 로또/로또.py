def recur(numbers,start_idx):
    if len(numbers) == 6:
        print(*numbers)
        return
    for i in range(start_idx+1, len(lst)):
        recur(numbers + [lst[i]], i)

while True:
    lst = list(map(int,input().split()))
    if lst[0] == 0 : break

    k, lst = lst[0], lst[1:]
    recur([], -1)

    print()
