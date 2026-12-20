check = "aeiou"

while True:
    k = input().lower()
    if k == "#":
        break
    cnt = 0
    for i in check:
        cnt += k.count(i)
    print(cnt)