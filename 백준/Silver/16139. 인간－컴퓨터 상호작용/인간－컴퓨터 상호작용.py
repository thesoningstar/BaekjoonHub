import sys
input = sys.stdin.readline
t = list(map(lambda x : ord(x)-97,input()))


prefix = [[0] for i in range(26)]

for i in range(26):
    temp = 0
    for k in t:
        if i == k:
            temp += 1
        prefix[i].append(temp)
# print(prefix[0])
n = int(input())
for _ in range(n):
    c,l,r = input().split()
    l,r = int(l),int(r)
    c = ord(c) - 97
    res = prefix[c][r+1] - prefix[c][l+1 -1]
    print(res)