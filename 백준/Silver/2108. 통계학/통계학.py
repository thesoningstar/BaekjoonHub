from sys import stdin
from collections import Counter

n = int(input())


num = []
for _ in range(n):
  num.append(int(stdin.readline()))
num.sort()
t = 0
cnt = Counter(num).most_common(2)
if len(num) > 1:
  if cnt[0][1] == cnt[1][1]:
    t = cnt[1][0]
  else:
    t = cnt[0][0]
else:
  t = cnt[0][0]


print(round(sum(num)/n))
print(num[n//2])
print(t)
print(abs(num[0]-num[-1]))