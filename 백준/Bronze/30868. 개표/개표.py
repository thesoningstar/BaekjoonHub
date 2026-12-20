n= int(input())

for _ in range(n):
    t = int(input())

    for i in range(t//5):
        print("++++", end = " ")
    for i in range(t%5):
        print("|", end = "")


    print()