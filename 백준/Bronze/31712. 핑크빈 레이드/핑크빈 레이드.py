c = []
d = []



for i in range(3):
    a,b = map(int,input().split())
    c.append(a)
    d.append(b)

h = int(input())

time = 0


while h > 0:

    for i in range(3):
        if time % c[i] == 0:
            h -= d[i]
    time += 1

print(time-1)