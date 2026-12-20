s = input()
cnts = [0,0]
t = s[0]

for i in range(1,len(s)):
    if s[i] != s[i-1]:
        if s[i-1] == "0":
            cnts[0] += 1
        else:
            cnts[1] += 1
if s[-1] == "0":
    cnts[0] += 1
else:
    cnts[1] += 1

res = min(cnts)

print(res)