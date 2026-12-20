t = input()

l = []
for i in range(1,len(t)+1):

    for j in range(len(t)+1 - i):
        temp = t[j:j+i]
        l.append(temp)

l = set(l)
result = len(l)

print(result)