word = input()

idx = 0

for i in range(len(word)):
    t = word[i:]
    if t == t[::-1]:
        idx = i
        break
res = idx + len(word)
print(res)