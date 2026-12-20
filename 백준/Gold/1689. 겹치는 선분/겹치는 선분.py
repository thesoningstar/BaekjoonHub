import sys
input = sys.stdin.readline
m = []
l = []
n = int(input())
for i in range(n):
    a, b = map(int, input().split())
    l.append(a)
    m.append(b)
o = sorted(l)
p = sorted(m)
cnt1 = 0
cnt2 = 0
sum = 0
max = 0

while True:
    if cnt1 == n:
        break
    if o[cnt1] < p[cnt2]:
        cnt1 += 1
        sum += 1
    elif o[cnt1] >= p[cnt2]:
        cnt2 += 1
        sum -= 1
    if sum > max:
        max = sum

print(max)