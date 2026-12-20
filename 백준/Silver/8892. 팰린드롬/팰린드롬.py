t = int(input())


for _ in range(t):
    n = int(input())
    words = []
    for i in range(n):
        t = input()
        words.append(t)
    res = 0
    for i in range(n):
        for j in range(n):
            if i != j:
                t = words[i]+words[j]
                if t == t[::-1]:
                    res = t
    print(res)


