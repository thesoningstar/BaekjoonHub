t, k = map(int, input().split())

for _ in range(t):
    n = int(input())
    s = list(input())
    res = []

    cnt = 0
    for i in range(n-1,-1,-1):
        if s[i] == "O" and cnt % 2 == 0 or s[i] == "M" and cnt % 2 == 1:
            res.append("O")
            cnt += 1
        else:
            res.append("M")
    res.reverse()
    print("YES")
    if k == 1:
        print("".join(res))
