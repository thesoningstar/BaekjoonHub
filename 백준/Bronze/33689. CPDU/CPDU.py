n = int(input())

cnt = 0

for i in range(n):
    t = input()
    if t[0] == "C":
        cnt += 1

print(cnt)