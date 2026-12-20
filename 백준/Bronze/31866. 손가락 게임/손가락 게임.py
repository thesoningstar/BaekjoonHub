a, b = map(int,input().split())

res = ""

if a == b:
    res = "="
elif a in [1,3,4] and b in [1,3,4]:
    res = "="
elif a in [1,3,4]:
    res = "<"
elif b in [1,3,4]:
    res = ">"
elif (a == 0 and b == 2) or (a == 2 and b == 5) or (a == 5 and b == 0):
    res = ">"
else:
    res = "<"

print(res)