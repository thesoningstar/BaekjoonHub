n = int(input())

d = {}
for i in range(n):
    name, log = input().split()
    if log == "enter":
        d[name] = True
    else:
        del d[name]

l = list(d.keys())
l.sort(reverse=True)

for i in l:
    print(i)