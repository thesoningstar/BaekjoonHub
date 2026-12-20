def find_fwall(wall):
    for i in range(w):
        if l[i] >= wall:
            return i
    return -1

h,w = map(int,input().split())
l = list(map(int,input().split()))
total = 0

for i in range(h):
    cnt = 0
    wall = i + 1
    start = find_fwall(wall)
    for j in l[start:]:
        if j >= wall:
            total += cnt
            cnt = 0
        else:
            cnt += 1

print(total)









