n = int(input())
s  = list(input())

target = "GSHS"

cnt = [0,0,0] #0: G, 1: S ,2:H

for i in s:
    if i == "G":
        cnt[0] += 1 
    elif i == "S":
        cnt[1] += 1
    elif i == "H":
        cnt[2] += 1
cnt[1] //= 2

res = min(cnt)
print(res)
        