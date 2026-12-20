n  = input()

k = "aeiou"

cnt = 0
for i in k:
    cnt += n.count(i)
print(cnt)