n = int(input())

l = []

for i in range(n):
    s, e = input().split()
    s = int(s[:2])*60 + int(s[2:])
    e = int(e[:2])*60 + int(e[2:])
    s -= 10
    e += 10
    l.append([s, e])
l.sort()

time = 600
anytime_list = [0]

for s,e in l:
    if time >= s:
        time  = max(time,e)
        continue

    temp = s - time
    anytime_list.append(temp)
    time = e
temp = 22*60 - time
anytime_list.append(temp)

res = max(anytime_list)
print(res)

