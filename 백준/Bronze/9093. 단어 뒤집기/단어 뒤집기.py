n = int(input())

for i in range(n):
    t = list(input().split())
    for i in t:
        print(i[::-1] ,end =" ")
    print()