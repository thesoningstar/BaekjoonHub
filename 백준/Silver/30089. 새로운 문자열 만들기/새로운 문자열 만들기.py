def sol(s):
    idx = 0
    for i in range(0,len(s)):
        temp = s[i:]
        idx = i
        if temp == temp[::-1]:
            break
    t = s[:idx]
    t = t[::-1]

    new_s = s + t
    print(new_s)



n = int(input())
for i in range(n):
    s = input()
    sol(s)