t = input()

m, s = map(int, t.split(":"))

s += m*60


btn = 0

btn += s//600
s %= 600
btn += s//60
s %= 60

if s < 30:
    btn += s // 10
    btn += 1
else:
    btn +=1
    s -= 30
    btn += s // 10

print(btn)