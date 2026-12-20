while True:
    s = input()
    if s  == "#":
        break
    s = s.lower()
    k = s[0]
    s = s[1:]

    cnt = s.count(k)
    print(k,cnt)