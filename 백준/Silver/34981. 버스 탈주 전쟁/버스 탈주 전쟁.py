x, y  = map(int,input().split())

n = int(input())

bus_time = []
for _ in range(n):
    a,b,d = map(int,input().split())
    b += a*60
    while b < 24*60:
        bus_time.append(b)
        b += d
bus_time.sort()

y += x*60
flag = bus_time[0]
for time in bus_time:
    if y <= time:
        flag = time
        break
print(f"{flag//60:02}:{flag%60:02}")