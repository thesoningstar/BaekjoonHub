def TtoS(s, t):
    if s == t:
        return 1
    if len(s) >= len(t):
        return 0
    ans = 0
    if t[-1] == "A":
        ans += TtoS(s, t[:-1])
    if t[0] == "B":
        ans += TtoS(s, t[1:][::-1])

    return ans

s = input()
t = input()

res = TtoS(s, t)

if res == 0:
    print(0)
else:
    print(1)



res = TtoS(s, t)