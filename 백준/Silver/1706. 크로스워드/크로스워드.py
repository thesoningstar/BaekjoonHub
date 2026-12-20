def check_word(k):
    k = k.split("#")
    for i in k:
        if len(i) > 1:
            return i
    return "zzzzzz"


r,c = map(int,input().split())
l = [input() for i in range(r)]

min_word = []
for i in l:
    min_word.append(check_word(i))

for i in range(c):
    temp = ""
    for j in range(r):
        temp += l[j][i]
    min_word.append(check_word(temp))


min_word.sort()
result = min_word[0]
print(result)