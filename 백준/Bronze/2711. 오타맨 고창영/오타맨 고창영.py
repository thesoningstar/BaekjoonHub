t = int(input())

for i in range(t):
    n, txt = input().split()
    n = int(n)

    txt = list(txt)

    txt[n-1] = ""
    for j in range(len(txt)):
        print(txt[j],end = "")

    print()