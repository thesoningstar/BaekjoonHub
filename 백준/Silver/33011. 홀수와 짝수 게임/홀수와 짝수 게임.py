t = int(input())

for _ in range(t):
    n = int(input())
    lst = list(map(int, input().split()))
    cnts = [0,0]
    for i in lst:
        cnts[i%2]+=1

    cnts.sort()
    big = cnts[-1]
    if big % 2 and big != cnts[0]:
        print("amsminn")
    else:
        print("heeda0528")