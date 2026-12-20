n = int(input())

l = []

d = {}

for i in range(n):
    name,ring_state = input().split()
    if ring_state == "-": continue
    if ring_state not in d:
        d[ring_state] = 1
    else:
        d[ring_state] += 1
    l.append([ring_state,name])

couple_l = []
for key, values in d.items():
    if values == 2:
        temp = []
        for ring_state, name in l:
            if key == ring_state:
                temp.append(name)
        couple_l.append(temp)

couple_cnt = len(couple_l)

print(couple_cnt)
for i in couple_l:
    print(*i)