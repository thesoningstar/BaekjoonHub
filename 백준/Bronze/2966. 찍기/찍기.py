p1 = "ABCABC"*2
p2 = "BABC"*3
p3 = "CCAABB"*2
n = int(input())
s = input()
num = [[0,"Adrian"],[0,"Bruno"],[0,"Goran"]]
for i in range(n):
    idx = i % 12
    if s[i] == p1[idx]:
        num[0][0]+=1
    if s[i] == p2[idx]:
        num[1][0]+=1
    if s[i] == p3[idx]:
        num[2][0]+=1


num.sort()
big = num[-1][0]
l = []
for i in range(3):
    if big == num[i][0]:
        l.append(num[i][1])
l.sort()
print(big)
print(*l, sep = "\n")


